# a = bytes.hex(b"\x12A")
# b = a.encode()
# c = b"\x78A"
# d = c.decode()
# print(b)
# print(d)
# print(a)
# e = a.encode()
# f = bytes.hex(e) 

# """
# Step 3: .hex()

# Each byte becomes two hex digits:

# 0x31 → "31"

# 0x32 → "32"

# 0x34 → "34"

# 0x31 → "31"
# """
# print(e)
# print(f)

# g = 67
# print(g.to_bytes(20, 'big'))


import sys
# ans = b"c283e8cac7aaf1cf"
# ans = ans.hex()
# # sys.stdout.buffer.write(ans)
# print(ans, end="")
c = b"\xd1\xa2\x9e\xfc\xfd\xdc\x97\xd3"
c = int.from_bytes(c)
c = format(c, "b")
print(c)
c = c.encode()
print(c)
print(c.decode())
# d = int(c, 2)
# d = c.encode()
# print(d)
# print(c.encode(), end="")
# correct_password = int.to_bytes(int(correct_password, 2), length=len(correct_password) // 8, byteorder="big")
# print(correct_password, end="")
# print(bytes.fromhex(correct_password))
# sys.stdout.buffer.write(bytes.fromhex(correct_password))
# a = sys.stdout(correct_password)
# print(a)