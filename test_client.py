from livekit import api
import asyncio

async def main():
    # Générer un token pour rejoindre la room
    token = api.AccessToken(api_key="devkey", api_secret="secret") \
        .with_identity("test-user") \
        .with_name("Test User") \
        .with_grants(api.VideoGrants(room_join=True, room="test-room")) \
        .to_jwt()
    
    print("✅ Token généré !")
    print(f"URL  : ws://localhost:7880")
    print(f"Room : test-room")
    print(f"Token: {token}")
    print()
    print("👉 Utilisez ce token sur https://agents-playground.livekit.io")

asyncio.run(main())