import sys

if len(sys.argv) != 2:
    print("Usage: python update_image.py <image:tag>")
    sys.exit(1)

image = sys.argv[1]

with open("deployment.yaml") as f:
    data = f.read()

start = data.find("image:")
end = data.find("\n", start)
updated = data[:start] + f"image: {image}" + data[end:]

with open("deployment.yaml", "w") as f:
    f.write(updated)

print("Deployment manifest updated.")
