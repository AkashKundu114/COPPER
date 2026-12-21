"""Application-Layer Data Firewall and PII/Credential Sanitizer.

Architectural Clarification (ISS-08 / COPPER-AUD-10-EGRESS):
This component operates strictly as an in-memory application-layer regex sanitizer
with cryptographic SHA-256 audit hashing. It is NOT an operating system network socket
filter, Windows Filtering Platform (WFP) driver, eBPF packet interdictor, or hardware
airgap. It enforces privacy boundaries at the application string boundary by masking
passwords, API tokens, cryptographic private keys, emails, SSNs, credit cards, and local
filesystem paths before data leaves user context into vector databases, log outputs, or
authorized external queries.
"""

import hashlib
import re
from dataclasses import dataclass, field
from enum import Enum


class DataClass(str, Enum):
    PUBLIC = "public"
    INTERNAL = "internal"
    PERSONAL = "personal"
    SENSITIVE = "sensitive"
    RESTRICTED = "restricted"
    SECRET = "secret"


@dataclass
class FirewallResult:
    redacted_text: str
    classification: DataClass
    redaction_count: int
    audit_hash: str = ""
    redacted_categories: list[str] = field(default_factory=list)


_PATTERNS: list[tuple[re.Pattern, str, DataClass]] = [
    (
        re.compile(r"-----BEGIN (?:[A-Z0-9_-]+ )?PRIVATE KEY-----[\s\S]*?-----END (?:[A-Z0-9_-]+ )?PRIVATE KEY-----"),
        "•••PRIVATE_KEY_REDACTED•••",
        DataClass.SECRET,
    ),
    (re.compile(r"\bsk-ant-[a-zA-Z0-9_\-]{20,}\b"), "sk-ant-•••REDACTED•••", DataClass.SECRET),
    (re.compile(r"sk-[a-zA-Z0-9_\-]{20,}"), "sk-•••REDACTED•••", DataClass.SECRET),
    (re.compile(r"\b(AKIA[0-9A-Z]{16})\b"), "•••AWS_KEY_REDACTED•••", DataClass.SECRET),
    (
        re.compile(r"(?i)\b(aws[_-]?secret[_-]?access[_-]?key)\s*[:=]\s*[A-Za-z0-9/+=]{40}\b"),
        "•••AWS_SECRET_REDACTED•••",
        DataClass.SECRET,
    ),
    (
        re.compile(r"\b(gh[pousr]_[A-Za-z0-9_]{36,255}|github_pat_[A-Za-z0-9_]{82})\b"),
        "•••GITHUB_TOKEN_REDACTED•••",
        DataClass.SECRET,
    ),
    (re.compile(r"\bhf_[a-zA-Z0-9]{34,}\b"), "hf_•••REDACTED•••", DataClass.SECRET),
    (
        re.compile(r"\b([a-zA-Z0-9+.-]+://[^:\s/]+):([^@\s/]+)@"),
        r"\1:•••PASSWORD_REDACTED•••@",
        DataClass.SECRET,
    ),
    (
        re.compile(r"(?i)\b(api[_-]?key|access[_-]?token|secret[_-]?key)\s*[:=]\s*\S+"),
        "•••CREDENTIAL_REDACTED•••",
        DataClass.SECRET,
    ),
    (
        re.compile(r"(?i)\b(password|passwd|pwd)\s*[:=]\s*([\"'][^\"'\s]+[\"']|\S+)"),
        "•••PASSWORD_REDACTED•••",
        DataClass.SECRET,
    ),
    (re.compile(r"(?i)\bAuthorization:\s*Bearer\s+\S+"), "Authorization: Bearer •••REDACTED•••", DataClass.SECRET),
    (re.compile(r"\b[\w.+-]+@[\w-]+\.[\w.-]+\b"), "•••EMAIL_REDACTED•••", DataClass.SENSITIVE),
    (
        re.compile(r"\b(?:\+?\d{1,3}[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}\b"),
        "•••PHONE_REDACTED•••",
        DataClass.SENSITIVE,
    ),
    (re.compile(r"\b\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\b"), "•••IP_REDACTED•••", DataClass.SENSITIVE),
    (re.compile(r"(?:/home/|/Users/|C:\\Users\\)[\w.\\/ -]+"), "•••PATH_REDACTED•••", DataClass.PERSONAL),
    (re.compile(r"\b\d{3}-\d{2}-\d{4}\b"), "•••SSN_REDACTED•••", DataClass.SENSITIVE),
    (re.compile(r"\b(?:\d[ -]*?){13,19}\b"), "•••CREDIT_CARD_REDACTED•••", DataClass.SENSITIVE),
]


def classify_and_redact(text: str) -> FirewallResult:
    if text is None:
        return FirewallResult(
            redacted_text="",
            classification=DataClass.PUBLIC,
            redaction_count=0,
            audit_hash="",
            redacted_categories=[],
        )
    if not isinstance(text, str):
        text = str(text)

    severity_order = [
        DataClass.PUBLIC,
        DataClass.INTERNAL,
        DataClass.PERSONAL,
        DataClass.SENSITIVE,
        DataClass.SECRET,
        DataClass.RESTRICTED,
    ]
    worst = DataClass.PUBLIC
    redaction_count = 0
    result_text = text
    categories: list[str] = []
    for pattern, replacement, classification in _PATTERNS:
        result_text, n = pattern.subn(replacement, result_text)
        if n:
            redaction_count += n
            categories.append(classification.value)
            if severity_order.index(classification) > severity_order.index(worst):
                worst = classification

    audit_hash = hashlib.sha256(text.encode("utf-8")).hexdigest()[:16] if redaction_count > 0 else ""

    return FirewallResult(
        redacted_text=result_text,
        classification=worst,
        redaction_count=redaction_count,
        audit_hash=audit_hash,
        redacted_categories=categories,
    )


def redact(text: str) -> str:
    return classify_and_redact(text).redacted_text
