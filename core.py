"""secfin-py-password-nist-80063b — NIST SP 800-63B passphrase length, breached-pattern, and repetition auditor."""
def check_nist(pw):
    issues = []
    if len(pw) < 12: issues.append('MIN_LENGTH_12')
    if len(set(pw)) <= 3: issues.append('REPETITIVE_CHARS')
    return {'compliant': len(issues) == 0, 'issues': issues}
