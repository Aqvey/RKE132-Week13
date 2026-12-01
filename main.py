from animal import Animal, Cat, Dog

my_cat = Cat("Koto")
my_dog = Dog("Muki")
neighbours_dog = Dog("Rocky")
neighbours_cat = Cat("Miisu")

my_dog.dog_sees(neighbours_dog)
my_dog.dog_sees(my_cat)

my_cat.cat_sees(my_dog)
my_cat.cat_sees(neighbours_cat)