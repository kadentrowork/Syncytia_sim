import os
from cellpose import models, io

# Set the path to the directory containing the images
input_dir = 'C:\\Users\\sybbure-creative\\Desktop\\Kadens research stuff\\kaden\\dec 13 pupa 3'
output_dir = 'C:\\Users\\sybbure-creative\\Desktop\\Kadens research stuff\\kaden\\output dec 13 pupa 3'

# Load the Cellpose model (use 'cyto' for cytoplasmic segmentation)
model = models.Cellpose(model_type='cyto')

# List all files in the directory
files = [f for f in os.listdir(input_dir) if f.endswith('.tif')]

# Create output directory if it doesn't exist
os.makedirs(output_dir, exist_ok=True)

# Loop over each file
for file in files:
    # Construct the full file path
    file_path = os.path.join(input_dir, file)
    
    # Read the image
    img = io.imread(file_path)
    
    # Segment the image
    masks, flows, styles, diams = model.eval(img, channels=[0, 0])

    # Save the segmented image
    output_path = os.path.join(output_dir, file)
    io.imsave(output_path, masks)

print(f'Segmented images saved to {output_dir}')