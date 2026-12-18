# =====================================
#          YUTA MUSIC BOT
#            DATABASE
# =====================================

from motor.motor_asyncio import AsyncIOMotorClient
from config import MONGO_URL

mongo_client = None
database = None

users_collection = None
chats_collection = None
sudo_collection = None


async def init_database():

    global mongo_client
    global database
    global users_collection
    global chats_collection
    global sudo_collection

    if not MONGO_URL:
        print("[DATABASE] MongoDB URL not configured.")
        return False

    mongo_client = AsyncIOMotorClient(MONGO_URL)

    database = mongo_client["YUTA_MUSIC_BOT"]

    users_collection = database["users"]
    chats_collection = database["chats"]
    sudo_collection = database["sudo_users"]

    await mongo_client.admin.command("ping")

    print("[DATABASE] Connected successfully!")

    return True


async def close_database():

    global mongo_client

    if mongo_client:
        mongo_client.close()
        print("[DATABASE] Connection closed.")


async def add_user(user_id):

    if users_collection is not None:
        await users_collection.update_one(
            {"user_id": user_id},
            {"$set": {"user_id": user_id}},
            upsert=True
        )


async def add_chat(chat_id):

    if chats_collection is not None:
        await chats_collection.update_one(
            {"chat_id": chat_id},
            {"$set": {"chat_id": chat_id}},
            upsert=True
        )


async def get_all_chats():

    if chats_collection is None:
        return []

    return await chats_collection.find(
        {}
    ).to_list(length=None)


async def get_all_users():

    if users_collection is None:
        return []

    return await users_collection.find(
        {}
    ).to_list(length=None)
