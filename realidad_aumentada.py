import cv2 # Importa la libreria Opencv para procesamiento de imagenes
import numpy as np # Importa Numpy para operaciones con matrices
import os

def menu_ar():
    try:
        while True:
            opt = input(
                "Seleccione una operación:\n"
                "1 -> Generar marcadores ArUco\n"
                "2 -> Leer marcadores ArUco\n"
                "0 -> Salir\n"
                "Opcion: "
            ).strip()
            
            if opt not in {'0','1','2'}:
                print("Seleccione una opcion valida (0,1,2).")
                continue
            if opt == '1':
                generador_aruaco()
            elif opt == '2':
                realidad_aumentada()
            elif opt == '0' :
                print("Fin AR")
                break
    except KeyboardInterrupt:
        print("\nInterrupcion detectada. Saliendo del menú.")
    except EOFError :
        print("\nEntrada no disponible. Saliendo del menú.")

def generador_aruaco():
    """
    Genera y guarda imágenes de marcadores ArUco en el disco utilizando el diccionario 4x4_50.

    Funcionalidad:
    - Crea un directorio llamado 'marcadores' si no existe.
    - Utiliza el diccionario ArUco DICT_4X4_50 para generar marcadores con IDs del 0 al 5.
    - Cada marcador se genera como una imagen de 400x400 pixeles.
    - Las imágenes se guardan en formato PMG con nombres 'marker_0.png' hasta 'marker_5.png'.

    Requisitos:
    - OpenCV con el módulo `cv2.aruco` disponible (requiere `opencv-control-python`).
    - Permisos de escritura en el directorio actual.

    Salida:
    - Se generan 6 archivos de imagen en la carpeta `marcadores`.
    - Se imprime un mensaje de confirmación al finalizar.
    """
    # Directorio onde guardar los marcadores
    
    output_dir = "marcadores"
    os.makedirs(output_dir, exist_ok=True)
    
    # Usa el diccinario ArUco correcto
    aruco_dict = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_4X4_50)
    
    # Geneara los 6 marcadores
    for id_marker in range(6):
        # Crea el marcador (nuevo metodo)
        img = cv2.aruco.generateImageMarker(aruco_dict,id_marker,400)

        # Guarda el marcador como imagen PNG
        cv2.imwrite(f"{output_dir}/maker_{id_marker}.png",img)
    
    print("Marcardores generados exitosamente")


def realidad_aumentada():
    """
    Detecta marcadores ArUco en tiempo real desde una cámara y superpone imágenes específicas sobre cada marcador reconocido utilizando una transformación por homografía.

    Funcionalidad:
    - Carga imágenes asociadas a IDs de marcadores ArUco (de 0 a 5).
    - Verifica que todas las imágenes estén correctamente cargadas.
    - Inicializa la cámara y el detector ArUco con un diccionario 4x4 (50 marcadores posibles).
    - Detecta marcadores en tiempo real en cada frame capturado.
    - Para cada marcador detectado con un ID válido, proyecta una imagen sobre él usando homografía.
    - Muestra el resultado en una ventana de visualización en tiempo real.
    - Finaliza al presionar la tecla ESC.

    Requisitos:
    - OpenCV con módulo aruco ('opencv-contrib-python')
    - Imágenes disponibles en el mismo directorio imagenes con los nombres:
        'burro.jpg', 'caballo.jpg', 'cerdo.jpg', 'perro.jpg', 'gato.jpg', 'vaca.jpg'

    Nota:
    - La cámara utilizada es la de índice 1 (modificable según el sistema).
    """
    
    # Carga 6 imagenes diferentes y las asigna a IDs de marcadores
    imagenes = {
        0 : cv2.imread("image/burro.jpg"),
        1 : cv2.imread("image/caballo.jpg"),
        2 : cv2.imread("image/cerdo.jpg"),
        3 : cv2.imread("image/perro.jpg"),
        4 : cv2.imread("image/gato.jpg"),
        5 : cv2.imread("image/vaca.jpg"),
    }
    
    # Verfifica que todas las imagenes se hayan cargado correctamente
    
    for id_img, img in imagenes.items():
        if img is None:
            print(f"Error: No se pudo cargar la imagen asociada al ID {id_img}")
    
    # Crea el diccionario de marcadores Aruco (de tipo 4x4 con 50 IDs posibles)
    aruco_dict = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_4X4_50)
    
    # crea los parametros por defecto para la detencion de marcadores
    parameters = cv2.aruco.DetectorParameters()
    
    # Crea los parametros por defecto ArUco con el diccionario y los parametros definidos
    detector = cv2.aruco.ArucoDetector(aruco_dict, parameters)
    
    # Inica la camara (Indice 1, puede variar segun el sistema)
    cap = cv2.VideoCapture(0)
    
    # Bucle principal de captura y procesamiento
    while True:
        ret, frame = cap.read() 
        if not ret: # si no puede capturar el frame termina el bucle
            break
        
        # Detecta los marcadores ArUco con el frame
        corners, ids, _ = detector.detectMarkers(frame)
        
        if ids is not None: # Si se detectaron IDs de marcadores
            for corner, marker_id in zip(corner,ids.flatten()): # Itera sobre cada marcador
                if marker_id in imagenes: # Si el ID esta en el diccionario de imagenes
                    img_to_overlay = imagenes[marker_id] # Obtiene la imagen correspondiente

                    # Obtiene las esquinas del marcador detectado (puntos de destino)
                    pts_dst = np.array(corner[0], dtype="float32")
                    
                    # Obtiene dimensiones de la imagen a proyectar
                    h, w = img_to_overlay.shape[:2]
                    
                    # Define las esquinas de la imagen (puntos de origen)
                    
                    pts_src = np.array([
                        [0,0],
                        [w-1, 0],
                        [w-1, h-1],
                        [0,h-1]
                    ], dtype="float32")
                    
                    # Calcula la matriz de homografia para tranformar la imagen
                    matrix, _ = cv2.findHomography(pts_src,pts_dst)
                    
                    # Aplica la transformacion (warp) para ajustar la imagen al marcador
                    warped_image = cv2.warpPerspective(img_to_overlay,matrix,(frame.shape[1], frame.shape[0]))
                    
                    # Crea una mascara negra del tamaño del frame
                    mask = np.zeros((frame.shape[0], frame.shape[1]), dtype="uint8")
                    
                    # Dibuja un poligono balnco donde se colacora la imagen
                    cv2.fillConvexPoly(mask,pts_dst.astype(int), 255)
                    
                    # Elimina el area del marcador original en el frame
                    frame = cv2.bitwise_and(frame, frame, mask=cv2.bitwise_not(mask))
                    
                    # Super pone la imagen proyectada al frame original
                    frame = cv2.add(frame, warped_image)
        
        # Muestra el frame resultante en una ventana
        cv2.imshow('Realidad Aumentada', frame)
        
        # Espera 1 ms y sale si se presiona la tecla esc (codigo 27)
        if cv2.waitKey(1) & 0xFF == 27:
            break
    
    # Libera la camara y cierra las ventanas al finalizar
    cap.release()
    cv2.destroyAllWindows()