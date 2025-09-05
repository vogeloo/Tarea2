import numpy as np

def rot_x(x, y, z, theta):
    '''
    Calcula la rotación de un punto 3D alrededor del eje X.

    Parameters:
        x (float): La coordenada x del punto a rotar.
      
        y (float): La coordenada y del punto a rotar.
     
        z (float): La coordenada z del punto a rotar.
      
        theta (float): El ángulo de rotación en radianes.
        thta = np.pi / 2

    Returns:
        np.ndarray: El vector 3D rotado como un array de NumPy.
    '''
    punto = np.array([x, y, z])
    matriz_rotacion_x = np.array([
        [1, 0, 0],
        [0, np.cos(theta), -np.sin(theta)],
        [0, np.sin(theta), np.cos(theta)]
    ])
    punto_rotado = np.dot(matriz_rotacion_x, punto)
    return punto_rotado


def rot_y(x, y, z, theta):
    '''
    Calcula la rotación de un punto 3D alrededor del eje Y.

    Parameters:
        x (float): La coordenada x del punto a rotar.
        y (float): La coordenada y del punto a rotar.
        z (float): La coordenada z del punto a rotar.
        theta (float): El ángulo de rotación en radianes.

    Returns:
        np.ndarray: El vector 3D rotado como un array de NumPy.
    '''
    punto = np.array([x, y, z])
    matriz_rotacion_y = np.array([
        [np.cos(theta), 0, np.sin(theta)],
        [0, 1, 0],
        [-np.sin(theta), 0, np.cos(theta)]
    ])
    punto_rotado = np.dot(matriz_rotacion_y, punto)
    return punto_rotado



def rot_z(x, y, z, theta):
    '''
    Calcula la rotación de un punto 3D alrededor del eje Z.

    Parameters:
        x (float): La coordenada x del punto a rotar.
        y (float): La coordenada y del punto a rotar.
        z (float): La coordenada z del punto a rotar.
        theta (float): El ángulo de rotación en radianes.

    Returns:
        np.ndarray: El vector 3D rotado como un array de NumPy.
    '''
    punto = np.array([x, y, z])
    matriz_rotacion_z = np.array([
        [np.cos(theta), -np.sin(theta), 0],
        [np.sin(theta), np.cos(theta), 0],
        [0, 0, 1]
    ])
    punto_rotado = np.dot(matriz_rotacion_z, punto)
    return punto_rotado



def rotar(x, y, z, theta, axis):
    '''
    Rota un punto 3D alrededor del eje especificado (X, Y o Z).

    Parameters:
        x (float): La coordenada x del punto a rotar.
        y (float): La coordenada y del punto a rotar.
        z (float): La coordenada z del punto a rotar.
        theta (float): El ángulo de rotación en radianes.
        axis (str): El eje de rotación, debe ser 'x', 'y' o 'z'.

    Returns:
        np.ndarray: El vector 3D rotado.
    '''
    if axis == 'x':
        return rot_x(x, y, z, theta)
    elif axis == 'y':
        return rot_y(x, y, z, theta)
    elif axis == 'z':
        return rot_z(x, y, z, theta)
    else:
        raise ValueError("Eje de rotación no válido. Use 'x', 'y' o 'z'.")




if __name__ == "__main__":
    # coordenadas
    x_punto = 1.0
    y_punto = 2.0
    z_punto = 3.0
    angulo_rad = np.pi / 2
    eje_rotacion = 'z'

    # Funcion rotar
    punto_rotado = rotar(x_punto, y_punto, z_punto, angulo_rad, eje_rotacion)

    print(f"El punto original es: ({x_punto}, {y_punto}, {z_punto})")
    print(f"El punto rotado alrededor del eje {eje_rotacion} es:")
    print(punto_rotado)