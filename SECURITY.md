# Security Policy

## Supported Versions

| Version | Supported | Security Updates |
|---------|-----------|------------------|
| 1.0.x   | Yes       | Available        |
| < 1.0.0 | No        | No longer supported |

## Reporting a Vulnerability

### How to Report
If you discover a security vulnerability, please report it responsibly:
1. Do NOT create a public issue.
2. Send an email to the security contact with SECURITY in the subject line.
3. Provide details about the vulnerability.
4. Include steps to reproduce (if applicable).

### What to Include
- Description of the vulnerability.
- Steps to reproduce the issue.
- Potential impact of the vulnerability.
- Any proof-of-concept or exploit code (if available).
- Suggested mitigation or fix (if known).

### Response Timeline
- Acknowledgment: within 48 hours.
- Initial Assessment: within one week.
- Resolution: based on severity and complexity.
- Public Disclosure: after the fix is released.

### Safe Harbor
We appreciate responsible disclosure and will acknowledge your report promptly, keep you informed of progress, credit you in release notes (if desired), and work with you on coordinated disclosure.

## Security Best Practices

### For Users
- Install from official sources only.
- Keep dependencies updated.
- Review the .env.example before deployment.
- Use environment variables for secrets.
- Enable logging for security monitoring.

### For Contributors
- Follow secure coding practices.
- Validate all inputs.
- Sanitize user inputs.
- Avoid hardcoding credentials.

## Security Features

### Input Validation
The project includes comprehensive input validation: type checking with type hints, range validation for parameters, pattern validation for strings, and schema validation for complex inputs.

### Error Handling
Secure error handling practices: no information leakage in error messages, graceful degradation for failures, logging of security-relevant events, and no stack traces in user-facing errors.

### Data Protection
- SHA256 hashing for deduplication.
- No storage of sensitive credentials.
- Secure handling of external API calls.
- Proper error handling for network operations.

### Dependency Management
- Regular dependency updates.
- Vulnerability scanning.
- Minimal dependency footprint.
- Review of new dependencies.

## Known Security Considerations

### External Dependencies
The project uses requests, feedparser, python-dateutil, and crawl4ai. These are maintained and updated regularly; review their security policies before use.

### Network Operations
The project performs network operations (web search, academic database queries, RSS feed fetching) with timeout configurations, retry logic with limits, error handling for failures, and no execution of untrusted code.

### File Operations
File system operations (reading configuration, writing to the knowledge base, logging) are performed with path validation, permission checks, safe file handling, and no arbitrary code execution.

## Vulnerability Response Process

### Severity Levels
- Critical: immediate risk, requires urgent patch.
- High: significant risk, patch as soon as possible.
- Medium: moderate risk, patch in next release.
- Low: minor risk, patch when convenient.

### Response Process
1. Triage: initial assessment and severity assignment.
2. Investigation: detailed analysis.
3. Fix Development: create and test the fix.
4. Release: publish the fixed version.
5. Disclosure: public disclosure with credit.

## Contact Information
For security-related questions, use GitHub private vulnerability reporting.

## Additional Resources
- GitHub Security Best Practices: https://docs.github.com/en/code-security
- OWASP Guidelines: https://owasp.org/
- Python Security: https://docs.python.org/3/security/index.html

Thank you for helping keep the craft-village-heritage-tourism project secure.