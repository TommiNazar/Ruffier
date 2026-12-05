# inst.py
# Aquí guardamos todos los textos y parámetros globales

# --- Configuración de la ventana (Página 19) ---
txt_title = 'Salud'
win_x, win_y = 200, 100
win_width, win_height = 1000, 600

# --- Textos Pantalla 1 (Bienvenida) ---
txt_hello = '¡Bienvenido al Programa de detección de estado de salud!'
txt_instruction = ('Esta aplicación le permite usar la prueba de Ruffier para hacer un diagnóstico inicial de su salud.\n'
                   'La prueba de Ruffier es un conjunto de ejercicios físicos diseñados para evaluar el rendimiento cardíaco durante el esfuerzo físico.\n'
                   'El sujeto está en posición supina durante 5 minutos y se mide su pulso durante 15 segundos;\n'
                   'luego, en 45 segundos, el sujeto realiza 30 sentadillas.\n'
                   'Cuando termina el ejercicio, el sujeto se tumba y se mide su pulso nuevamente durante los primeros 15 segundos y luego durante los últimos 15 segundos del primer minuto del período de recuperación.\n'
                   '¡Importante! Si se siente mal durante la prueba (mareos, tinnitus, dificultad para respirar, etc.), detenga la prueba y consulte a un médico.')
txt_next = 'Iniciar'

# --- Textos Pantalla 2 (Prueba) ---
txt_name = 'Ingrese su nombre completo:'
txt_years = 'Años cumplidos:'
txt_test1 = 'Túmbese boca arriba y tómese el pulso durante 15 segundos. Haga clic en el botón "Iniciar primera prueba" para iniciar el cronómetro. Escriba el resultado en el campo correspondiente.'
txt_test2 = 'Realice 30 sentadillas en 45 segundos. Para hacer esto, haga clic en el botón "Empezar a hacer sentadillas" para iniciar el contador.'
txt_test3 = 'Túmbese boca arriba y tómese el pulso durante los primeros 15 segundos del minuto, luego durante los últimos 15 segundos del minuto. Presione el botón "Iniciar prueba final" para iniciar el cronómetro. Los segundos que deben medirse se indican en verde y los minutos que no deben medirse se indican en negro. Anote los resultados en los campos correspondientes.'
txt_sendresults = 'Enviar resultados'
btn_start_test1 = 'Iniciar primera prueba'
btn_start_test2 = 'Empezar a hacer sentadillas'
btn_start_test3 = 'Iniciar prueba final'

# --- Textos Pantalla 3 (Resultados) ---
txt_index = 'Índice de Ruffier: '
txt_workheart = 'Rendimiento cardíaco: '
txt_res1 = "excelente"
txt_res2 = "bueno"
txt_res3 = "satisfactorio"
txt_res4 = "malo"
txt_res5 = "muy malo"
txt_no_data = "no hay datos para esta edad" # <--- Nuevo texto del PDF