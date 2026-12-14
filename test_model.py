from deepforest import main

print("Loading Tree Detection Model...")

model = main.deepforest()

model.load_model()

print("Tree Detection Model Loaded Successfully!")