from httpx import AsyncClient
import pytest


@pytest.mark.asyncio
async def test_moderation_negative(client: AsyncClient) -> None:
    # create conversation
    cid = (await client.post("/conversations", json={"title": "Moderation"})).json()["id"]

    # add bad message (contains 'spam' -> moderated False)
    bad = await client.post(
        f"/conversations/{cid}/messages", json={"role": "user", "content": "This is SPAM content!!"}
    )
    assert bad.status_code == 201
    assert bad.json()["moderated"] is False

    # add good message
    good = await client.post(
        f"/conversations/{cid}/messages", json={"role": "assistant", "content": "Let's keep it clean."}
    )
    assert good.status_code == 201
    assert good.json()["moderated"] is True

    # summary should NOT include spam
    s = await client.get(f"/conversations/{cid}/summary")
    assert s.status_code == 200
    text = s.json()["text"]
    assert "SPAM" not in text
    assert "keep it clean" in text
