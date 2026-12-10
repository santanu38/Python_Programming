def print_kwargs(**kwargs):
    for key,value in kwargs.items():
        print(f"{key}:{value}")

print_kwargs(name="shkatiman")
print_kwargs(name="shkatiman",power="lazer")
print_kwargs(name="shkatiman",power="lazer",enemy="dr jhakash")
