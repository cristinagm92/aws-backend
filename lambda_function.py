
import json

# -----------------------------
#  DICCIONARIO DE NOMBRES
# -----------------------------
datos = {
    "Elena": {
        "email": "elena.jimbla@gmail.com",
        "mensaje": "Elena, enhorabuena por llegar hasta el final del bootcamp. Has demostrado una fuerza increíble. Te deseo toda la suerte del mundo en tu camino, tanto dentro del tech como fuera de él. Sigue adelante con esa energía."
    },
    "Irina": {
        "email": "irinaostojicnieto@gmail.com",
        "mensaje": "Irina, felicidades por haber llegado hasta aquí. No ha sido fácil, pero lo has conseguido. Te deseo lo mejor en tu futuro profesional y personal. Que este sea solo el comienzo de grandes cosas."
    },
    "Irene": {
        "email": "irene.hoz.atero@gmail.com",
        "mensaje": "Irene, llegar al final del bootcamp ya dice mucho de ti. Ojalá encuentres oportunidades que te hagan brillar dentro y fuera del mundo tech. Mucho ánimo en lo que venga."
    },
    "Clara": {
        "email": "claragarciaolias@gmail.com",
        "mensaje": "Clara, enhorabuena por haber superado este reto. Has demostrado constancia y valentía. Te deseo éxito en todo lo que te propongas, en tecnología y en la vida."
    },
    "Noemi": {
        "email": "",
        "mensaje": "Noemi, felicidades por haber llegado hasta el final. No todo el mundo aguanta este ritmo, y tú lo has hecho. Te deseo suerte en tu camino, sea tech o no. Sigue adelante con confianza."
    },
    "Jazmin": {
        "email": "jazmins845@gmail.com",
        "mensaje": "Jazmín, enhorabuena por completar el bootcamp. Has demostrado una fuerza enorme. Te deseo lo mejor en tu futuro, dentro y fuera del mundo tech. Que sigas creciendo siempre."
    },
    "Marina": {
        "email": "marinasabatmar99@gmail.com",
        "mensaje": "Marina, felicidades por llegar hasta aquí. Ha sido un camino intenso, pero lo has logrado. Te deseo mucha suerte en lo que venga, tanto en tecnología como en cualquier proyecto personal."
    },
    "Neyde": {
        "email": "neydegabriela08@gmail.com",
        "mensaje": "Neyde, enhorabuena por haber llegado al final del bootcamp. Tu esfuerzo ha dado frutos. Te deseo éxito en tu futuro, ya sea en tech o donde tú decidas brillar. Mucho ánimo."
    },
    "Marianela": {
        "email": "marianela.gomez.linkedin@gmail.com",
        "mensaje": "Marianela, felicidades por completar este camino. No ha sido fácil, pero aquí estás. Te deseo lo mejor en tu futuro profesional y personal. Que sigas avanzando con esa fuerza."
    },
    "Cristina": {
        "email": "christty_92@hotmail.com",
        "mensaje": "Cristina, enhorabuena por llegar viva al final del bootcamp. Has demostrado una constancia enorme. Te deseo suerte en todo lo que venga, dentro y fuera del mundo tech. Sigue confiando en ti."
    },
    "Paula": {
        "email": "paula.mtnezcantero@gmail.com",
        "mensaje": "Paula, felicidades por haber llegado hasta el final. Has demostrado que puedes con todo. Te deseo lo mejor en tu futuro, tanto en tecnología como en cualquier camino que elijas."
    },
    "Nuria": {
        "email": "nuria.campo7@gmail.com",
        "mensaje": "Nuria, enhorabuena por completar el bootcamp. Ha sido un reto grande, pero lo has superado. Te deseo mucha suerte en tu futuro profesional y personal. Sigue adelante con fuerza."
    },
    "Sara": {
        "email": "sara.gavilan.castro@gmail.com",
        "mensaje": "Sara, felicidades por llegar al final. No todo el mundo lo consigue, y tú sí. Te deseo lo mejor en tu camino, dentro y fuera del tech. Mucho ánimo para lo que venga."
    },
    "Gina": {
        "email": "gini_go@hotmail.com",
        "mensaje": "Gina, enhorabuena por haber llegado hasta aquí. Has demostrado una gran capacidad de esfuerzo. Te deseo suerte en tu futuro, sea en tecnología o donde tú decidas estar."
    },
    "María": {
        "email": "",
        "mensaje": "María, felicidades por completar este reto. Ha sido un camino intenso, pero lo has logrado. Te deseo lo mejor en tu futuro, tanto profesional como personal."
    },
    "Jessica": {
        "email": "jessica.vld.rdi@gmail.com",
        "mensaje": "Jessica, enhorabuena por llegar al final del bootcamp. Has demostrado una gran dedicación. Te deseo mucha suerte en lo que venga, dentro y fuera del mundo tech."
    },
    "Almudena": {
        "email": "",
        "mensaje": "Almudena, felicidades por haber llegado hasta aquí. No ha sido fácil, pero lo has conseguido. Te deseo lo mejor en tu futuro, sea tech o no. Mucho ánimo."
    },
    "Magdala": {
        "email": "mpereznimo@gmail.com",
        "mensaje": "Magdala, enhorabuena por completar el bootcamp. Tu esfuerzo ha dado frutos. Te deseo suerte en tu camino, dentro y fuera del mundo tecnológico."
    },
    "Ana": {
        "email": "anainez@icloud.com",
        "mensaje": "Ana, felicidades por haber llegado al final. Has demostrado una gran fortaleza. Te deseo lo mejor en tu futuro profesional y personal. Sigue avanzando con confianza."
    },
    "Andrea": {
        "email": "ndr.gauger@gmail.com",
        "mensaje": "Andrea, enhorabuena por completar este camino. Ha sido un reto grande, pero lo has superado. Te deseo mucha suerte en lo que venga, en tech y en la vida."
    }
}

# -----------------------------
#  FUNCIÓN PRINCIPAL LAMBDA
# -----------------------------
def lambda_handler(event, context):
    nombre = event.get("nombre")

    if not nombre or nombre not in datos:
        return {
            "statusCode": 400,
            "headers": {"Content-Type": "application/json"},
            "body": json.dumps({"mensaje": "Nombre no encontrado"})
        }

    info = datos[nombre]

    return {
        "statusCode": 200,
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps({
            "mensaje": info["mensaje"]
        })
    }
