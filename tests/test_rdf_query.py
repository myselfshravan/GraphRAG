from rdflib import URIRef

from query_function.rdf_query import convert_to_uri, query_rdf, sanitize_term, sparql_literal

BASE = "http://example.org/mesh/"


def test_convert_to_uri_normalises_mesh_terms():
    assert convert_to_uri("Mouth Neoplasms", BASE) == URIRef(BASE + "_Mouth_Neoplasms_")
    assert convert_to_uri("  Carcinoma, Squamous Cell ", BASE) == URIRef(BASE + "_Carcinoma_Squamous_Cell_")


def test_convert_to_uri_handles_missing_terms():
    assert convert_to_uri(None, BASE) is None


def test_sanitize_term_strips_quotes_and_underscores():
    assert sanitize_term("'Mouth_Neoplasms'") == "Mouth Neoplasms"
    assert sanitize_term("") == ""


def test_sparql_literal_escapes_quotes_and_backslashes():
    assert sparql_literal('Say "hi"') == 'Say \\"hi\\"'
    assert sparql_literal("a\\b") == "a\\\\b"


TTL = """
@prefix schema: <http://schema.org/> .
@prefix ex: <http://example.org/> .
@prefix mesh: <http://example.org/mesh/> .

ex:a1 a ex:Article ; schema:name "One" ; schema:description "Abs one" ;
    schema:datePublished "2020" ; ex:access "open" ;
    schema:about mesh:_Mouth_Neoplasms_ , mesh:_Tongue_ .
ex:a2 a ex:Article ; schema:name "Two" ; schema:description "Abs two" ;
    schema:datePublished "2021" ; ex:access "open" ;
    schema:about mesh:_Tongue_ .
mesh:_Mouth_Neoplasms_ a ex:MeSHTerm .
mesh:_Tongue_ a ex:MeSHTerm .
"""

QUERY = """
PREFIX schema: <http://schema.org/>
PREFIX ex: <http://example.org/>
SELECT ?article ?title ?abstract ?datePublished ?access ?meshTerm
WHERE {
  ?article a ex:Article ; schema:name ?title ; schema:description ?abstract ;
           schema:datePublished ?datePublished ; ex:access ?access ; schema:about ?meshTerm .
  ?meshTerm a ex:MeSHTerm .
}
"""


def test_query_rdf_ranks_articles_by_matching_mesh_terms(tmp_path):
    ttl = tmp_path / "graph.ttl"
    ttl.write_text(TTL)
    ranked = query_rdf(str(ttl), QUERY, ["Mouth Neoplasms", "Tongue"])
    titles = [str(data["title"]) for _, data in ranked]
    assert titles == ["One", "Two"]
    assert len(ranked[0][1]["meshTerms"]) == 2
