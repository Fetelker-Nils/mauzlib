def import_(name, from_=False, as_=False, from_name=None, as_name=None):
    ns = {}
    
    # Konsistenzprüfung
    if not from_ and from_name is not None:
        raise TypeError("Wenn from_ = False, darf from_name nicht gesetzt sein")
    if not as_ and as_name is not None:
        raise TypeError("Wenn as_ = False, darf as_name nicht gesetzt sein")
    if from_ and from_name is None:
        raise TypeError("Wenn from_ = True, muss from_name gesetzt sein")
    if as_ and as_name is None:
        raise TypeError("Wenn as_ = True, muss as_name gesetzt sein")

    # Import-Befehle
    if from_ and as_:
        exec(f"from {from_name} import {name} as {as_name}", ns)
        return ns[as_name]
    elif from_:
        exec(f"from {from_name} import {name}", ns)
        return ns[name]
    elif as_:
        exec(f"import {name} as {as_name}", ns)
        return ns[as_name]
    else:
        exec(f"import {name}", ns)
        return ns[name]
