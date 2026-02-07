def is_valid_password(p):
    return (
        len(p)>=8 and
        any(c.islower() for c in p) and
        any(c.isupper() for c in p) and
        any(c.isdigit() for c in p)
    )
