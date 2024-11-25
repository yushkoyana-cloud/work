def count_unique_characters(message: str) -> dict:
    list_unique = dict()
    for char in message:
        if char in list_unique:
            list_unique[char] += 1
        else:
            list_unique[char] = 1
    return list_unique


#
message = "Today is a beautiful day! The sun is shining and the birds are singing.".lower()

ans_lambda = count_unique_characters(message)
ans_def = list(filter(lambda current_user: ans_lambda.get(current_user) == 1, ans_lambda))
print("Количество уникальных символов в строке:", len(ans_def))
