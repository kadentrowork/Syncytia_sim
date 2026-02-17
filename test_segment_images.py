import os
from cellpose import models, io

# Set the path to the directory containing the images
input_dir = 'C:\\Users\\sybbure-creative\\Desktop\\Kadens research stuff\\kaden\\inputs'
output_dir = 'C:\\Users\\sybbure-creative\\Desktop\\Kadens research stuff\\kaden\\outputs'

# Load the Cellpose model (use 'cyto' for cytoplasmic segmentation)
model = models.Cellpose(model_type='cyto')

# Function to process a directory of images
def process_directory(input_directory, output_directory):
    # List all files in the directory
    files = [f for f in os.listdir(input_directory) if f.endswith('.tif')]

    # Create output directory if it doesn't exist
    os.makedirs(output_directory, exist_ok=True)

    # Loop over each file
    for file in files:
        # Construct the full file path
        file_path = os.path.join(input_directory, file)
        
        # Read the image
        img = io.imread(file_path)
        
        # Segment the image
        masks, flows, styles, diams = model.eval(img, channels=[0, 0])

        # Save the segmented image
        output_path = os.path.join(output_directory, file)
        io.imsave(output_path, masks)

# Loop over all subdirectories in the input directory
for root, dirs, files in os.walk(input_dir):
    for dir_name in dirs:
        input_subdir = os.path.join(root, dir_name)
        output_subdir = os.path.join(output_dir, dir_name)
        process_directory(input_subdir, output_subdir)

print(f'Segmented images saved to corresponding folders in {output_dir}')