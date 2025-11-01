import requests
from django.shortcuts import render

def index(request):
    return render(request, 'index.html')

def word(request):
    search = request.GET.get('search')
    meaning = None
    synonyms = []
    antonyms = []

    if search:
        url = f"https://api.dictionaryapi.dev/api/v2/entries/en/{search}"
        response = requests.get(url)

        if response.status_code == 200:
            data = response.json()[0]

            # Meaning
            try:
                meaning = data["meanings"][0]["definitions"][0]["definition"]
            except:
                meaning = "No meaning found."

            # Loop meanings to collect synonyms & antonyms
            try:
                for meaning_set in data["meanings"]:
                    # From meaning-level synonyms
                    synonyms.extend(meaning_set.get("synonyms", []))
                    antonyms.extend(meaning_set.get("antonyms", []))

                    # From definition-level synonyms
                    for definition in meaning_set["definitions"]:
                        synonyms.extend(definition.get("synonyms", []))
                        antonyms.extend(definition.get("antonyms", []))

                if not synonyms:
                    synonyms = ["No synonyms found."]
                else:
                    synonyms = list(set(synonyms))  # remove duplicates

                if not antonyms:
                    antonyms = ["No antonyms found."]
                else:
                    antonyms = list(set(antonyms))

            except:
                synonyms = ["No synonyms found."]
                antonyms = ["No antonyms found."]

        else:
            meaning = "No meaning found."
            synonyms = ["No synonyms found."]
            antonyms = ["No antonyms found."]

    context = {
        "word": search,
        "meaning": meaning,
        "synonyms": synonyms,
        "antonyms": antonyms
    }
    return render(request, "word.html", context)
