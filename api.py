import nlpcloud

class Api:
    def __init__(self):
        self.api_key = "2628797c3d0a9dc8ae07939c208081a10ebb2c84"

    def ner(self, para, search_ner):
        client = nlpcloud.Client("finetuned-llama-3-70b", self.api_key, gpu=True)
        response = client.entities(para, searched_entity=search_ner)
        return response

    def lang_detect(self, para):
        client = nlpcloud.Client("python-langdetect", "2628797c3d0a9dc8ae07939c208081a10ebb2c84", gpu=False)
        response = client.langdetection(para)
        return response

    def senti_analysis(self, para):
        client = nlpcloud.Client("finetuned-llama-3-70b", self.api_key, gpu=True)
        response = client.sentiment(para)
        if "scored_labels" in response:
            scores = [i["score"] for i in response["scored_labels"]]
            best_index = max(range(len(scores)), key=scores.__getitem__)
            return response["scored_labels"][best_index]["label"]
        return response

    def summarization(self, para):
        client = nlpcloud.Client("finetuned-llama-3-70b", self.api_key, gpu=True)
        response = client.summarization(para, size="small")
        return response

    def headline(self, para):
        client = nlpcloud.Client("t5-base-en-generate-headline", self.api_key, gpu=False)
        response = client.generation(para)
        return response["generated_text"]

    def semantic(self, para_1, para_2):
        client = nlpcloud.Client("paraphrase-multilingual-mpnet-base-v2", self.api_key, gpu=False)
        response = client.semantic_similarity([para_1, para_2])
        return response

    def grammar_correction(self, para):
        client = nlpcloud.Client("bart-large-cnn", self.api_key, gpu=False)
        response = client.gs_correction(para)
        return response
