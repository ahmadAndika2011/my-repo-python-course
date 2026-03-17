def not_success():
    return "Wake up, you can't keep scrolling TikTok."


def keep_strong():
    return "You have to stay strong."


def success(today):
    if today == "not":
        return not_success()
    else:
        return keep_strong()


successed = success(input("Are you successful now? "))
print(successed)
