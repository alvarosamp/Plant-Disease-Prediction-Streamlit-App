import numpy as np
import streamlit as st
import cv2
from keras.models import load_model

#Carregando o modelo
model = load_model(r'C:\Users\vish8\OneDrive\Desktop\Projetos\Plant Disease Prediction Streamlit App\Modelos\plant_disease.h5')
#Nome das classes
CLASS_NAMES = ['Corn-Common_rust', 'Potato-Early_blight', 'Tomato-Bacterial_spot']

#Setting title of app
st.title('Plant Disease Detection')
st.write("Upload an image of a plant leaf to detect diseases")

#Upload de imagem
plant_image = st.file_uploader("Choose an image...", type=["jpg", "jpeg", "png"])

if plant_image is not None:
    #Convert the file to an opencv image
    file_bytes = np.asarray(bytearray(plant_image.read()), dtype=np.uint8)
    opencv_image = cv2.imdecode(file_bytes, 1)
    
    #Display the image
    st.image(opencv_image, channels='BGR', caption='Uploaded Image', use_column_width=True)
    
    #Add predict button
    if st.button('Predict'):
        #Resizing the image
        opencv_image_resized = cv2.resize(opencv_image, (256,256))
        #Convert image to 4 Dimension
        opencv_image_resized = opencv_image_resized.reshape(1,256,256,3)
        #Normalize the image
        opencv_image_resized = opencv_image_resized / 255.0
        
        #Make Prediction
        Y_pred = model.predict(opencv_image_resized)
        result = CLASS_NAMES[np.argmax(Y_pred)]
        confidence = np.max(Y_pred) * 100
        
        st.success(f"This is {result.split('-')[0]} leaf with {result.split('-')[1]}")
        st.info(f"Confidence: {confidence:.2f}%")