import torch
import torchvision.models as models
import torchvision.transforms as transforms
from PIL import Image

# Define our target classes and the penalty weight they add to a trail
HAZARD_CLASSES = {
    0: {"name": "clear_path", "weight": 0.0},
    1: {"name": "flooded", "weight": 3.0},       # Major obstacle
    2: {"name": "fallen_tree", "weight": 2.0},   # Moderate obstacle
    3: {"name": "snow_ice", "weight": 2.5}       # Slippery/Dangerous
}

def load_model():
    # Load a ResNet18 architecture
    model = models.resnet18(weights='DEFAULT')
    
    # ResNet usually classifies 1000 objects. We freeze it and change the final 
    # layer to output only our 4 specific hazard classes.
    num_ftrs = model.fc.in_features
    model.fc = torch.nn.Linear(num_ftrs, len(HAZARD_CLASSES))
    
    # NOTE: For your final project presentation, you will train this model on a 
    # dataset of trail images and load your saved weights here like this:
    # model.load_state_dict(torch.load('hazard_weights.pth'))
    
    model.eval() # Lock the model for inference (disables training mode)
    return model

# We load the model once into memory when Django starts, 
# not every time a user uploads a photo.
cv_model = load_model()

def analyze_hazard_image(image_path):
    try:
        image = Image.open(image_path).convert('RGB')
        
        # These are the exact mathematical crops and color normalizations 
        # required by PyTorch vision models
        transform = transforms.Compose([
            transforms.Resize(256),
            transforms.CenterCrop(224),
            transforms.ToTensor(),
            transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]),
        ])
        
        # Apply transforms and add a fake "batch" dimension (1, 3, 224, 224)
        image_tensor = transform(image).unsqueeze(0) 
        
        with torch.no_grad(): # Tell PyTorch not to calculate gradients (saves RAM)
            outputs = cv_model(image_tensor)
            
            # Convert raw output numbers into percentages (0.0 to 1.0)
            probabilities = torch.nn.functional.softmax(outputs, dim=1)[0]
            
            # Find the highest probability
            confidence, predicted_idx = torch.max(probabilities, 0)
            
        idx = predicted_idx.item()
        hazard_data = HAZARD_CLASSES[idx]
        
        return hazard_data["name"], round(confidence.item(), 2), hazard_data["weight"]
        
    except Exception as e:
        print(f"Computer Vision Error: {e}")
        return "error_processing", 0.0, 0.0