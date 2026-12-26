# title, category index, scene, lines: Spanish prompt | German intention | accepted answers separated ;
D=[
('Einreise am Flughafen',2,'Sie stehen an der Passkontrolle.', '''Buenos días. ¿Me muestra su pasaporte?|Begrüßen Sie und reichen Sie den Pass.|Buenos días, aquí está mi pasaporte;Aquí está mi pasaporte
¿Cuál es el motivo de su viaje?|Sagen Sie, dass Sie Urlaub machen.|Vengo de vacaciones;Estoy de vacaciones;Estoy aquí de vacaciones
¿Cuánto tiempo se va a quedar?|Sie bleiben zwei Wochen.|Me quedo dos semanas;Voy a quedarme dos semanas
Muy bien. Bienvenido. Que tenga buen viaje.|Bedanken Sie sich.|Muchas gracias;Gracias'''),
('Gepäck fehlt',2,'Am Gepäckschalter fehlt Ihr Koffer.', '''Buenas tardes. ¿En qué le puedo ayudar?|Sagen Sie, dass Ihr Koffer nicht angekommen ist.|Mi maleta no ha llegado;No ha llegado mi maleta
¿Tiene su tarjeta de embarque?|Übergeben Sie die Bordkarte.|Sí, aquí está;Aquí está mi tarjeta de embarque
¿Dónde se hospeda?|Sagen Sie, dass Sie in einem Hotel im Zentrum wohnen.|Me hospedo en un hotel en el centro;Estoy en un hotel en el centro
Vamos a buscar su maleta.|Fragen Sie, wann Sie den Koffer bekommen.|¿Cuándo voy a recibir mi maleta?;¿Cuándo recibiré mi maleta?'''),
('Taxi zum Hotel',3,'Sie möchten vom Flughafen ins Hotel.', '''Buenas tardes. ¿Adónde vamos?|Bitten Sie, zu diesem Hotel gebracht zu werden.|¿Me lleva a este hotel?;¿Puede llevarme a este hotel?;A este hotel, por favor
Claro, está en el centro.|Fragen Sie nach dem Preis bis ins Zentrum.|¿Cuánto cobra hasta el centro?;¿Cuánto cuesta hasta el centro?
Son veinte dólares.|Fragen Sie, ob Kartenzahlung möglich ist.|¿Puedo pagar con tarjeta?;¿Acepta tarjeta?
Ya llegamos. Aquí está su hotel.|Bedanken Sie sich und verabschieden Sie sich.|Muchas gracias, hasta luego;Gracias, hasta luego'''),
('Hotel-Check-in',4,'Sie sind an der Hotelrezeption.', '''Buenas tardes. ¿Tiene una reserva?|Sagen Sie, dass Sie eine Reservierung haben.|Sí, tengo una reserva;Tengo una reservación;Tengo una reserva
¿A nombre de quién?|Sagen Sie, dass die Reservierung auf Ihren Namen läuft (Beispiel: Müller).|A nombre de Müller;Está a nombre de Müller
Su habitación está en el segundo piso.|Fragen Sie, ob das Frühstück inbegriffen ist.|¿Está incluido el desayuno?;¿El desayuno está incluido?
Sí, de siete a diez.|Fragen Sie nach dem WLAN-Passwort.|¿Cuál es la contraseña del wifi?;¿Cuál es la clave del wifi?'''),
('Problem im Hotel',4,'Die Klimaanlage ist kaputt.', '''Recepción, buenas noches. ¿En qué le ayudo?|Erklären Sie, dass die Klimaanlage nicht funktioniert.|No funciona el aire acondicionado;El aire acondicionado no funciona
Vamos a enviar a alguien mañana.|Fragen Sie nach einem anderen Zimmer.|¿Tiene otra habitación?;¿Me puede dar otra habitación?
Sí, tenemos una en el tercer piso.|Bitten Sie um ein ruhiges Zimmer.|Quisiera una habitación tranquila;Me gustaría una habitación tranquila
Perfecto, venga a recepción.|Bedanken Sie sich.|Muchas gracias;Gracias'''),
('Restaurantbesuch',5,'Sie möchten zu zweit essen gehen.', '''Buenas noches. ¿Cuántas personas son?|Bitten Sie um einen Tisch für zwei.|Una mesa para dos, por favor;Somos dos
Aquí tienen. ¿Algo de beber?|Bestellen Sie stilles Wasser.|Agua sin gas, por favor;Quisiera agua sin gas
¿Qué desean comer?|Bestellen Sie Fisch ohne Schärfe.|Para mí, el pescado, sin picante, por favor;Quisiera pescado sin picante;El pescado sin picante, por favor
¿Algo más?|Bitten Sie um die Rechnung.|La cuenta, por favor;¿Me trae la cuenta, por favor?'''),
('Frühstück im Café',5,'Sie sind in einem kleinen Café.', '''Buenos días. ¿Qué desea tomar?|Bestellen Sie einen Kaffee ohne Zucker.|Un café sin azúcar, por favor;Quisiera un café sin azúcar
Tenemos pan, huevos y fruta.|Bestellen Sie Eier und Obst.|Huevos y fruta, por favor;Quisiera huevos y fruta
¿Para aquí o para llevar?|Sagen Sie: zum Mitnehmen.|Para llevar;Para llevar, por favor
Son cinco dólares.|Fragen Sie, ob Karten akzeptiert werden.|¿Aceptan tarjetas?;¿Aceptan tarjeta?;¿Puedo pagar con tarjeta?'''),
('Auf dem Markt',6,'Sie möchten ein Souvenir kaufen.', '''Buenos días. ¿Busca algo especial?|Sagen Sie, dass Sie sich nur umschauen.|Solo estoy mirando;Solo miro
Mire, tenemos estas bolsas.|Fragen Sie nach dem Preis.|¿Cuánto vale esto?;¿Cuánto cuesta esto?;¿Cuánto cuesta?
Cuesta quince dólares.|Fragen Sie nach etwas Günstigerem.|¿Tiene algo más barato?;¿Hay algo más barato?
Esta cuesta diez.|Sagen Sie, dass Sie es nehmen.|Me lo llevo;Me llevo esta;Me la llevo'''),
('Nach dem Weg fragen',3,'Sie möchten ins Stadtzentrum.', '''Hola. ¿Necesita ayuda?|Fragen Sie nach dem Weg ins Zentrum.|¿Cómo llego al centro?;¿Cómo puedo llegar al centro?
Siga recto y gire a la derecha.|Fragen Sie, ob es weit ist.|¿Está lejos?;¿Queda lejos?
No, está a diez minutos a pie.|Bitten Sie um langsameres Wiederholen.|¿Puede repetirlo más despacio, por favor?;Más despacio, por favor;¿Puede repetirlo, por favor?
Claro. Recto y a la derecha.|Bedanken Sie sich.|Muchas gracias;Gracias'''),
('Busfahrt',3,'Sie stehen an einer Bushaltestelle.', '''Buenos días. ¿Adónde quiere ir?|Fragen Sie, ob dieser Bus ins Zentrum fährt.|¿Este bus va al centro?;¿Este autobús va al centro?
Sí, sale en quince minutos.|Fragen Sie, wie lange die Fahrt dauert.|¿Cuánto tarda el viaje?;¿Cuánto dura el viaje?
Unos cuarenta minutos.|Fragen Sie nach dem Fahrpreis.|¿Cuánto cuesta el boleto?;¿Cuánto cuesta el pasaje?;¿Cuánto cuesta?
Dos dólares. Puede pagar aquí.|Sagen Sie, dass Sie bar bezahlen.|Pago en efectivo;Voy a pagar en efectivo'''),
('Mietwagen',3,'Sie sind bei einer Autovermietung.', '''Buenas tardes. ¿Tiene una reserva?|Sagen Sie, dass Sie einen Mietwagen brauchen.|Necesito un carro de alquiler;Necesito un auto de alquiler
Tenemos un carro pequeño disponible.|Fragen Sie nach dem Preis pro Tag.|¿Cuánto cuesta por día?;¿Cuánto cuesta al día?
Cuarenta dólares al día.|Fragen Sie, ob die Versicherung inbegriffen ist.|¿Está incluido el seguro?;¿El seguro está incluido?
Sí, el seguro básico.|Fragen Sie nach der nächsten Tankstelle.|¿Dónde está la gasolinera más cercana?;¿Dónde queda la gasolinera más cercana?'''),
('Nationalpark',7,'Sie möchten eine Wanderung machen.', '''Bienvenido al parque. ¿Qué desea?|Fragen Sie nach dem Eintrittspreis.|¿Cuánto cuesta la entrada?
Diez dólares por persona.|Fragen Sie, ob es Führungen gibt.|¿Hay visitas guiadas?;¿Hay tours guiados?
Sí, la próxima sale a las diez.|Fragen Sie, wo der Wanderweg beginnt.|¿Dónde empieza el sendero?;¿Dónde comienza el sendero?
Al lado de la entrada.|Fragen Sie, ob Fotografieren erlaubt ist.|¿Puedo tomar fotos?;¿Puedo sacar fotos?;¿Se puede tomar fotos?'''),
('In der Apotheke',8,'Sie benötigen Hilfe bei Beschwerden.', '''Buenas tardes. ¿Qué le pasa?|Sagen Sie, dass Sie Kopfschmerzen haben.|Me duele la cabeza;Tengo dolor de cabeza
¿Tiene fiebre?|Verneinen Sie.|No, no tengo fiebre;No
¿Tiene alguna alergia?|Sagen Sie, dass Sie keine Allergien haben (Übungsrolle).|No tengo alergias;No, no tengo ninguna alergia
Entiendo. ¿Algo más?|Fragen Sie, wo ein Arzt ist.|¿Dónde hay un médico?;¿Dónde puedo encontrar un médico?'''),
('Verlorener Reisepass',8,'Sie bitten an einem Schalter um Hilfe.', '''Buenas tardes. ¿Qué pasó?|Sagen Sie, dass Sie Ihren Reisepass verloren haben.|He perdido mi pasaporte;Perdí mi pasaporte
¿Sabe dónde lo perdió?|Sagen Sie, dass Sie es nicht wissen.|No sé;No lo sé
Tiene que ir a la policía.|Bitten Sie darum, die Polizei anzurufen.|¿Puede llamar a la policía?;Llame a la policía, por favor
Por supuesto.|Bedanken Sie sich für die Hilfe.|Muchas gracias por su ayuda;Gracias por ayudarme;Muchas gracias'''),
('Smalltalk unterwegs',9,'Sie lernen jemanden kennen.', '''Hola, mucho gusto. ¿De dónde es usted?|Sagen Sie, dass Sie aus Deutschland kommen.|Soy de Alemania;Vengo de Alemania
¡Qué bien! ¿Es su primera vez aquí?|Sagen Sie, dass Sie zum ersten Mal hier sind.|Es mi primera vez aquí;Sí, es mi primera vez aquí
¿Qué le gusta hacer?|Sagen Sie, dass Sie Fotografie mögen.|Me gusta la fotografía;Me gusta tomar fotos
Hay muchos lugares bonitos aquí.|Fragen Sie nach empfehlenswerten Orten.|¿Qué lugares me recomienda visitar?;¿Qué lugares me recomienda?'''),
('SIM-Karte und Internet',11,'Sie suchen eine Möglichkeit, mobil erreichbar zu sein.', '''Hola. ¿En qué le puedo ayudar?|Sagen Sie, dass Sie eine SIM-Karte kaufen möchten.|Quisiera comprar una tarjeta SIM;Quiero comprar una tarjeta SIM
Tenemos una con datos para dos semanas.|Fragen Sie, wie viel sie kostet.|¿Cuánto cuesta?;¿Cuánto vale?
Diez dólares.|Fragen Sie, ob hier WLAN verfügbar ist.|¿Hay wifi?;¿Tienen wifi?
Sí, claro.|Bitten Sie um das Passwort.|¿Cuál es la contraseña del wifi?;¿Cuál es la clave del wifi?'''),
('Gespräch retten',0,'Sie haben eine Erklärung nicht verstanden.', '''Mire, tiene que ir a la terminal y tomar el bus de las nueve.|Sagen Sie, dass Sie es nicht verstehen.|No entiendo;No lo entiendo
¿No habla español?|Sagen Sie, dass Sie ein bisschen Spanisch sprechen.|Hablo un poco de español;Sí, hablo un poco de español
Ah, entiendo. Le explico otra vez.|Bitten Sie, langsamer zu sprechen.|Más despacio, por favor;¿Puede hablar más despacio, por favor?
El bus sale a las nueve.|Bitten Sie, es aufzuschreiben.|¿Puede escribirlo, por favor?;¿Me lo puede escribir?'''),
('Ausflug buchen',7,'Sie möchten eine Tour am nächsten Tag machen.', '''Hola. ¿Busca una excursión?|Sagen Sie, dass Sie morgen einen Ausflug machen möchten.|Quisiera hacer una excursión mañana;Me gustaría hacer una excursión mañana
Tenemos una al volcán.|Fragen Sie, wann die Tour abfährt.|¿A qué hora sale?;¿A qué hora sale la excursión?
A las ocho de la mañana.|Fragen Sie, wie viel sie kostet.|¿Cuánto cuesta?;¿Cuánto cuesta la excursión?
Treinta dólares.|Sagen Sie, dass Sie für zwei Personen reservieren möchten.|Quisiera reservar para dos personas;Quiero reservar para dos personas''')]
G=[
('Ser und estar','ser: Identität, Herkunft, typische Eigenschaften. estar: Ort und Zustand. Beispiel: Soy de Alemania. Estoy en el hotel.', [('Ich komme aus Deutschland.','___ de Alemania.','Soy'),('Ich bin im Hotel.','___ en el hotel.','Estoy'),('Wo ist der Flughafen?','¿Dónde ___ el aeropuerto?','está')]),
('Haben und brauchen','tener = haben: tengo, tienes, tiene. necesitar = brauchen: necesito, necesita. Tengo una reserva. Necesito ayuda.', [('Ich habe eine Reservierung.','___ una reserva.','Tengo'),('Ich brauche Hilfe.','___ ayuda.','Necesito'),('Haben Sie ein anderes Zimmer?','¿___ otra habitación?','Tiene')]),
('Höflich bestellen','Quisiera + Nomen oder Infinitiv; me gustaría + Nomen oder Infinitiv. Höflicher als quiero. ¿Me trae…? = Bringen Sie mir …?', [('Ich hätte gern einen Kaffee.','___ un café.','Quisiera'),('Ich würde gern bezahlen.','Me ___ pagar.','gustaría'),('Bringen Sie mir die Rechnung?','¿Me ___ la cuenta?','trae')]),
('Fragen stellen','¿Dónde? Ort; ¿Cuándo? Zeitpunkt; ¿Cuánto? Menge/Preis; ¿Cómo? Art und Weise; ¿Qué? Was.', [('Wo ist das Hotel?','¿___ está el hotel?','Dónde'),('Wie viel kostet es?','¿___ cuesta?','Cuánto'),('Wie komme ich ins Zentrum?','¿___ llego al centro?','Cómo')]),
('Gegenwart: regelmäßige Verben','hablar: hablo, hablas, habla; comer: como, comes, come; vivir: vivo, vives, vive. Usted nutzt die 3. Person Singular.', [('Ich spreche Spanisch.','___ español.','Hablo'),('Wo wohnen Sie?','¿Dónde ___ usted?','vive'),('Ich esse Fisch.','___ pescado.','Como')]),
('Können und müssen','poder: puedo, puedes, puede. tener que + Infinitiv = müssen. ¿Puedo pagar? Tengo que salir.', [('Kann ich mit Karte bezahlen?','¿___ pagar con tarjeta?','Puedo'),('Können Sie mir helfen?','¿Me ___ ayudar?','puede'),('Ich muss gehen.','Tengo ___ salir.','que')]),
('Es gibt und es gibt nicht','Hay ist die unpersönliche Form von haber: Hay un hotel. No hay agua. Estar für einen bestimmten Ort: ¿Dónde está el hotel?', [('Gibt es WLAN?','¿___ wifi?','Hay'),('Es gibt kein warmes Wasser.','No ___ agua caliente.','hay'),('Wo ist die Apotheke?','¿Dónde ___ la farmacia?','está')]),
('Zukunft mit ir a','voy, vas, va + a + Infinitiv. Voy a viajar = Ich werde reisen. ¿Va a salir? = Werden Sie abfahren?', [('Ich werde bar bezahlen.','___ a pagar en efectivo.','Voy'),('Ich werde morgen reisen.','Voy ___ viajar mañana.','a'),('Wann werden Sie abfahren?','¿Cuándo ___ a salir usted?','va')]),
('Artikel und Übereinstimmung','el/la, los/las; un/una. Adjektive passen sich oft an: una habitación tranquila, un carro pequeño.', [('ein ruhiges Zimmer','una habitación ___','tranquila'),('ein kleines Auto','un carro ___','pequeño'),('die Bohnen','___ frijoles','los')]),
('Vergangenheit für die Reise','Mit einfachen Formen erzählen: fui (ich war/ging), perdí (ich verlor), llegué (ich kam an), estuve (ich war). In Lateinamerika oft einfache Vergangenheit.', [('Ich verlor meinen Pass.','___ mi pasaporte.','Perdí'),('Ich kam gestern an.','___ ayer.','Llegué'),('Es war sehr lecker.','___ delicioso.','Estuvo')]),
('Verneinung und Mengen','No steht vor dem Verb: No entiendo. sin = ohne, con = mit, más = mehr, menos = weniger.', [('Ich verstehe nicht.','___ entiendo.','No'),('ohne Zucker','___ azúcar','sin'),('etwas günstiger','algo ___ barato','más')]),
('Gustar und Wünsche','Me gusta + Singular/Infinitiv; me gustan + Plural. Me gusta viajar. Me gustan los volcanes.', [('Ich mag Fotografie.','Me ___ la fotografía.','gusta'),('Ich mag Vulkane.','Me ___ los volcanes.','gustan'),('Ich würde gern reisen.','Me ___ viajar.','gustaría')])]
