from httpx import AsyncClient
import pytest


@pytest.mark.asyncio
async def test_happy_flow(client: AsyncClient) -> None:
    resp = await client.post("/conversations", json={"title": "Hello"})
    assert resp.status_code == 201, resp.text
    cid = resp.json()["id"]

    m1 = await client.post(f"/conversations/{cid}/messages", json={"role": "user", "content": "Hi there!"})
    assert m1.status_code == 201
    assert m1.json()["moderated"] is True

    m2 = await client.post(
        f"/conversations/{cid}/messages", json={"role": "assistant", "content": "Hello! How can I help?"}
    )
    assert m2.status_code == 201
    assert m2.json()["moderated"] is True

    s = await client.get(f"/conversations/{cid}/summary")
    assert s.status_code == 200
    text = s.json()["text"]
    assert "Hi there!" in text and "How can I help" in text
