def get_food_info(food,vector_db):

    docs = vector_db.similarity_search(food,k=1)

    return docs[0].page_content