

def remove_duplicates_dic(text):
    return "".join(dict.fromkeys(text))

def remove_duplicates_set(text):  # Can't preserve original order
    # return "".join(list(set(text)))
    return "".join(sorted(list(set(text))))

str_test = "Abba"
str_test = "Ane lagde Annemoner"
print(remove_duplicates_dic(str_test))
print(remove_duplicates_set(str_test))