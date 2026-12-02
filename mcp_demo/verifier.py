"""Tests automatiques du serveur d'exemple, sans réseau ni LLM."""
import asyncio

from mcp import Client

from bibliotheque_simple import mcp


async def main():
    async with Client(mcp) as client:                      # connexion en mémoire
        outils = {outil.name for outil in (await client.list_tools()).tools}
        assert outils == {"lister_livres", "rechercher_livres", "emprunter_livre"}, outils

        r = await client.call_tool("rechercher_livres", {"texte": "prince"})
        assert r.structured_content["result"][0]["code"] == "LIV-001"

        r = await client.call_tool("emprunter_livre", {"code": "LIV-002"})
        assert r.is_error and "déjà emprunté" in r.content[0].text

        r = await client.call_tool("emprunter_livre", {"code": "LIV-999"})
        assert r.is_error and "Aucun livre" in r.content[0].text

        reglement = await client.read_resource("bibliotheque://reglement")
        assert "14 jours" in reglement.contents[0].text

        prompt = await client.get_prompt("conseil_lecture", {"theme": "voyage"})
        assert "voyage" in prompt.messages[0].content.text

        # Bonnes pratiques (partie V)
        annotations = {o.name: o.annotations for o in (await client.list_tools()).tools}
        assert annotations["rechercher_livres"].read_only_hint is True
        assert annotations["lister_livres"].read_only_hint is True

        r = await client.call_tool("rechercher_livres", {"texte": "a"})        # min_length=2
        assert r.is_error, r

        r = await client.call_tool("emprunter_livre", {"code": "abc"})         # pattern LIV-\d{3}
        assert r.is_error, r

        r = await client.call_tool("emprunter_livre", {"code": "LIV-001"})
        assert not r.is_error and r.structured_content["disponible"] is False
        r = await client.call_tool("emprunter_livre", {"code": "LIV-001"})
        assert r.is_error and "déjà emprunté" in r.content[0].text

    print("Tous les tests passent.")


asyncio.run(main())
