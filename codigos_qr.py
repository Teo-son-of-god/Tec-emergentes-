import qrcode  # Para realizar operaciones con QR
import cv2  # Importa la librería OpenCV para procesamiento de imágenes

def gen_qr():
    """Genera un codigo QR a partir de una entrada digitada"""
    # Contenido del código QR
    data = input("Digite la entrada para el codigo QR: ")
    # Crear código QR
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )
    qr.add_data(data)
    qr.make(fit=True)
    # Crear imagen
    img = qr.make_image(fill="black", back_color="white")
    img.save("codigo_qr.png")
    print("Código QR generado y guardado como 'codigo_qr.png'")

def leer_qr_img():
    """Lee un codigo QR a partir de una imagen digitada"""
    # Carga la imagen que contiene el código QR desde un archivo
    imagen = cv2.imread("codigo_qr.png")
    # Inicializa el detector de códigos QR de OpenCV
    detector = cv2.QRCodeDetector()
    # Intenta detectar y decodificar el contenido del código QR en la imagen
    # data: texto contenido del QR
    # vertices: coordenadas del contorno del QR
    # rectified_qr_code: imagen del QR corregida geometricamente (si se desea usar)
    data, vertices, rectified_qr_code = detector.detectAndDecode(imagen)
    # Verifica si se ha decodificado correctamente algún contenido
    if data:
        print("Contenido del QR:")
        print(data)  # Muestra el contenido del código QR
        print("Primer elemento del QR:")
        print(data.split(", ")[0])  # Muestra el primer elemento del código QR
    else:
        # Si no se detectó ningún QR en la imagen
        print("No se detectó ningún código QR.")

def leer_qr_cam():
    """Lee un codigo QR a partir de una cámara"""
    # Abre la cámara por defecto (0 usualmente es la cámara integrada del equipo)
    cap = cv2.VideoCapture(0)
    # Crea un detector de códigos QR utilizando OpenCV
    detector = cv2.QRCodeDetector()
    # Mensaje inicial para indicar que está escaneando
    print("Escaneando... presiona 'q' para salir.")
    
    # Bucke principal para capturar video en tiempo real
    while True:
        # Lee un frame de la cámara (el primer valor se ignora con "_")
        _, frame = cap.read()

        # Intento detectar y decodificar un código QR en el frame
        data, bbox, _ = detector.detectAndDecode(frame)

        # Si se detecta una caja delimitadora (hay un QR presente)
        if bbox is not None:
        # Dibuja un polígono verde alrededor del QR detectado
            cv2.polylines(frame, [bbox.astype(int)], True, (0, 255, 0), 2)

            # Si también se logró decodificar el contenido del QR
            if data:
                print("QR detectado:", data)
                print("Primer elemento del QR:",data.split(", " )[0])

        # Nuestra el frame con el posible código QR en una ventana
        cv2.imshow("Escáner QR", frame)

        # Sale del bucke si se prestona la tecla 'q'
        if cv2.waitKey(1) == ord("q"):
            break

    # Libera la cámara para que pueda ser usada por otros programas
    cap.release()

    # Cierra todas las ventanas de OpenCV
    cv2.destroyAllWindows()

def menu_qr():
    try:
        while True:
            opt = input(
                "Seleccione una operación: \n"
                "1 -> Generar QR\n"
                "2 -> Leer QR desde imagen\n"
                "3 -> Leer QR desde cámara\n"
                "@ -> Salir\n"
                "Opción: "
            ).strip()

            if opt not in {'0', '1', '2', '3'}:
                print("Seleccione una opción válida (0, 1, 2 o 3).")
                continue

            if opt == '1':
                gen_qr()
            elif opt == '2':
                leer_qr_img()
            elif opt == '3':
                leer_qr_cam()
            elif opt == '0':
                print("Fin QR")
                break
    except KeyboardInterrupt:
        print("\nInterrupción detectada. Saliendo del menú.")
    except EOFError:
        print("\nEntrada no disponible. Saliendo del menú.")