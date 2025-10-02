try:
    import cv2
    import numpy as np
    from PIL import Image
    import os

    def deskew_image(image_path: str) -> str:
        """
        Deskew an image to correct its orientation
        """
        try:
            # Read the image
            img = cv2.imread(image_path)
            if img is None:
                return image_path
                
            # Convert to grayscale
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            
            # Find coordinates of all pixels greater than zero
            coords = np.column_stack(np.where(gray > 0))
            
            # Calculate the angle
            angle = cv2.minAreaRect(coords)[-1]
            
            if angle < -45:
                angle = -(90 + angle)
            else:
                angle = -angle
                
            # Rotate the image to deskew it
            (h, w) = img.shape[:2]
            center = (w // 2, h // 2)
            M = cv2.getRotationMatrix2D(center, angle, 1.0)
            rotated = cv2.warpAffine(img, M, (w, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
            
            # Save the deskewed image
            deskewed_path = image_path.replace(".jpg", "_deskewed.jpg").replace(".png", "_deskewed.png")
            cv2.imwrite(deskewed_path, rotated)
            
            return deskewed_path
        except Exception as e:
            print(f"Error deskewing image: {e}")
            return image_path

    def denoise_image(image_path: str) -> str:
        """
        Denoise an image to improve OCR quality
        """
        try:
            # Read the image
            img = cv2.imread(image_path)
            if img is None:
                return image_path
                
            # Apply denoising
            denoised = cv2.fastNlMeansDenoisingColored(img, None, 10, 10, 7, 21)
            
            # Save the denoised image
            denoised_path = image_path.replace(".jpg", "_denoised.jpg").replace(".png", "_denoised.png")
            cv2.imwrite(denoised_path, denoised)
            
            return denoised_path
        except Exception as e:
            print(f"Error denoising image: {e}")
            return image_path

    def auto_rotate_image(image_path: str) -> str:
        """
        Automatically rotate an image to the correct orientation
        """
        try:
            # Read the image
            img = cv2.imread(image_path)
            if img is None:
                return image_path
                
            # Convert to grayscale
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            
            # Apply threshold to get binary image
            _, binary = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
            
            # Find contours
            contours, _ = cv2.findContours(binary, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
            
            # Find the largest contour
            largest_contour = max(contours, key=cv2.contourArea)
            
            # Get the minimum area rectangle
            rect = cv2.minAreaRect(largest_contour)
            angle = rect[-1]
            
            # Rotate the image
            (h, w) = img.shape[:2]
            center = (w // 2, h // 2)
            M = cv2.getRotationMatrix2D(center, angle, 1.0)
            rotated = cv2.warpAffine(img, M, (w, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
            
            # Save the rotated image
            rotated_path = image_path.replace(".jpg", "_rotated.jpg").replace(".png", "_rotated.png")
            cv2.imwrite(rotated_path, rotated)
            
            return rotated_path
        except Exception as e:
            print(f"Error auto-rotating image: {e}")
            return image_path

    def preprocess_image(image_path: str) -> str:
        """
        Apply all preprocessing steps to an image
        """
        # Apply preprocessing steps
        processed_path = deskew_image(image_path)
        processed_path = denoise_image(processed_path)
        processed_path = auto_rotate_image(processed_path)
        
        return processed_path
        
except ImportError as e:
    print(f"OpenCV not available, using fallback implementation: {e}")
    
    def preprocess_image(image_path: str) -> str:
        """
        Fallback implementation when OpenCV is not available
        """
        # Simply return the original image path
        return image_path
        
    def deskew_image(image_path: str) -> str:
        """
        Fallback implementation when OpenCV is not available
        """
        return image_path
        
    def denoise_image(image_path: str) -> str:
        """
        Fallback implementation when OpenCV is not available
        """
        return image_path
        
    def auto_rotate_image(image_path: str) -> str:
        """
        Fallback implementation when OpenCV is not available
        """
        return image_path