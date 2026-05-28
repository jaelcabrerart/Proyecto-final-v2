import os
import tensorflow as tf
import numpy as np
import pandas as pd

def cargar_dataset():
    datos = pd.read_csv('water_potability_clean.csv')
    ph = datos['ph'].astype(np.float32).to_numpy()
    hardness = datos['Hardness'].astype(np.float32).to_numpy()
    solids = datos['Solids'].astype(np.float32).to_numpy()
    sulfate = datos['Sulfate'].astype(np.float32).to_numpy()
    conductivity = datos['Conductivity'].astype(np.float32).to_numpy()
    organicCA = datos['Organic_carbon'].astype(np.float32).to_numpy()
    trihalomethanes = datos['Trihalomethanes'].astype(np.float32).to_numpy()
    turbidity = datos['Turbidity'].astype(np.float32).to_numpy()

    #Limpiar dataset
    print(np.mean(ph))
    print(np.mean(hardness))
    print(np.mean(solids))
    print(np.mean(sulfate))
    print(np.mean(conductivity))
    print(np.mean(organicCA))
    print(np.mean(trihalomethanes))
    print(np.mean(turbidity))
    
    return ph, hardness, solids, sulfate, conductivity, organicCA, trihalomethanes, turbidity

def construir_modelo(num_classes):
    model = tf.keras.Sequential(
        [
            tf.keras.layers.Input(shape=(8,)),
            tf.keras.layers.Dense(32, activation="relu"),
            tf.keras.layers.Dense(16, activation="relu"),
            tf.keras.layers.Dense(num_classes, activation="softmax"),
        ]
    )

    model.compile(
        optimizer="adam",
        loss="mean_squared_error",
        metrics=["accuracy"],
    )
    return model

def entrenar_modelo():
    return "Modelo entrenado exitosamente"

def guardar_modelo():
    return "Modelo guardado exitosamente"

