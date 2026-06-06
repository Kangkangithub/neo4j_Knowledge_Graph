from neo4j import GraphDatabase

# Neo4j 数据库连接信息
# 使用 bolt 协议和默认端口 7687
uri = "bolt://localhost:7687"
driver = GraphDatabase.driver(uri, auth=("neo4j", "neo4j123456"))

def get_neo4j_data():
    with driver.session() as session:
        result = session.run("MATCH (n)-[r]->(m) RETURN n.name, type(r), m.name LIMIT 1000")
        nodes = set()
        links = []
        for record in result:
            source = record["n.name"]
            target = record["m.name"]
            link_type = record["type(r)"]
            nodes.add(source)
            nodes.add(target)
            links.append({"source": source, "target": target, "type": link_type})
        nodes = [{"id": node} for node in nodes]
        return {"nodes": nodes, "links": links}

if __name__ == "__main__":
    data = get_neo4j_data()
    print(data)