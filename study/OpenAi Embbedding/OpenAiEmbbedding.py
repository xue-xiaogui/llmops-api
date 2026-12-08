import numpy as np
import dotenv
from langchain_openai import OpenAIEmbeddings

dotenv.load_dotenv()

def cosine_similarity(vec1:list, vec2:list) -> float:
    # 计算传入两个向量的余弦相似度
    dot_product = np.dot(vec1, vec2)
    # 计算向量的长度
    vec1_norm = norm(vec1)
    vec2_norm = norm(vec2)
    # 计算余弦相似度
    return dot_product / (vec1_norm * vec2_norm)

embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
 
query_vector = embeddings.embed_query("我叫慕小课，我喜欢打篮球")

print(query_vector)
print(len(query_vector))

documents_vectors = embeddings.embed_documents(["我叫慕小课，我喜欢打篮球", "我叫慕小课，我喜欢踢足球"])

print(len(documents_vectors))

print("向量1和向量2的相似度", cosine_similarity(documents_vectors[0], documents_vectors[1]))
print("向量1和向量3的相似度", cosine_similarity(documents_vectors[0], documents_vectors[2]))
