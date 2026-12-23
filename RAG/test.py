from similarity_search import retrieve_context
query = "AWS"

results = retrieve_context(query)
#print(results)

for doc in results:

    print("-" * 50)

    print(doc.page_content)

    #print(doc.metadata)