import requests

def get_all_quote():
    all_quote = []
    url = "https://dummyjson.com/quotes"
    respone = requests.get(url)

    if respone.status_code != 200:
        return "ERROR"
    else:
        respone = respone.json()
        for i in range(30):
            data = respone["quotes"][i]
            quote = data["quote"]
            author = data["author"]
            result = f"Quote: {quote} - {author}"
            all_quote.append(result)

    return all_quote

def find_by_word(word):
    ls = get_all_quote()
    found = []
    for q in ls:
        if word.lower() in q.lower():
            found.append(q)

    if len(found) != 0:
        return found
    else:
        return "Error"        

def random_quote(num=1):
    quote_ls = []
    url = f"https://dummyjson.com/quotes/random/{num}"
    respone = requests.get(url)

    if respone.status_code != 200:
        return "Error"
    else:
        data = respone.json()
        print(type(data))
        print(data)
        for item in data:
            quote = item["quote"]
            author = item["author"]
            result = f"Quote: {quote} - {author}"
            quote_ls.append(result)
    return quote_ls        

    
if __name__ == "__main__":
    # r = get_all_quote() 
    # print(r) 

    # r = find_by_word("love")
    # print(r) 

    #r = random_quote()
    #print(r)
    pass   
