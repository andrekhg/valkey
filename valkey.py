import redis

r =  redis.StrictRedis(
    host = "c-c9q5asg245g56greg64d.rw.mdb.yandexcloud.net",
    port = 6379,
    password = "MyPass105",
)

r.set("foo", "bar")
print(r.get("foo"))
