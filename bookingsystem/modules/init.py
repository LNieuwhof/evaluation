


def pause():
    print("")
    input("Press Enter to continue .. ")
    print("")

def is_email_validated(email):
    ''' Check email if valid '''
    return '@' in email and '.' in email