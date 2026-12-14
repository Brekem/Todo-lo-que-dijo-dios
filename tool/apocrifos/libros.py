"""Los 20 libros de la Biblia etíope que no están en la Biblia común.

libro(clave, nombre, subtítulo, capítulos, contexto histórico, cita, de qué trata,
      qué es, por qué importa, explicación, cómo leerlo hoy, oración, categorías,
      temas, problemas)

El orden es el de la app: primero los libros que solo guarda la Iglesia
etíope (Enoc, Jubileos, Meqabyan), luego los demás.
"""

NOTA_CANON = (
    'La Iglesia Ortodoxa Etíope Tewahedo tiene una Biblia más grande que la de las demás '
    'iglesias: unos 81 libros. La Biblia común de los protestantes (como la Reina-Valera) '
    'tiene 66; la católica, 73. '
)

libro('enoc', 'Enoc', 'Los vigilantes, el Hijo del Hombre y el juicio', 108,
  NOTA_CANON + 'El libro de Enoc (llamado también 1 Enoc) se escribió por partes entre el siglo '
  'III antes de Cristo y el siglo I, en arameo. En la cueva de Qumrán, junto al mar Muerto, se '
  'encontraron pedazos en arameo, pero el libro completo solo se conservó en ge\'ez, la lengua '
  'antigua de Etiopía. Los judíos y la mayoría de las iglesias no lo cuentan como Escritura; la '
  'Iglesia etíope sí.',
  'Miren: el Señor viene con miles de sus santos para juzgar a todos.',
  'Enoc, el bisabuelo de Noé que "caminó con Dios" (Génesis 5:24), cuenta lo que vio: la caída de '
  'los ángeles llamados vigilantes, sus viajes por el cielo y la tierra, las visiones del Elegido '
  'o Hijo del Hombre, los movimientos del sol y la luna, la historia de Israel en forma de animales '
  'y las advertencias a los justos y a los pecadores.',
  'Es una colección de cinco libros: el de los Vigilantes (1-36), el de las Parábolas (37-71), el '
  'de los Astros (72-82), el de los Sueños (83-90) y la Carta de Enoc (91-108).',
  'Muchos han oído hablar de Enoc y de los "gigantes", pero pocos saben qué dice el libro de verdad '
  'ni por qué la Biblia lo menciona.',
  'Enoc es importante porque el Nuevo Testamento lo cita: Judas 14-15 copia casi palabra por palabra '
  'Enoc 1:9. También ayuda a entender cómo pensaban los judíos en tiempos de Jesús sobre los ángeles, '
  'el juicio y el Hijo del Hombre. Pero que Judas cite una frase no hace inspirado todo el libro: '
  'Pablo también citó poetas griegos (Hechos 17:28). Muchas cosas de Enoc, como los nombres de los '
  'ángeles o el calendario, no aparecen en la Biblia común.',
  'Léelo como un libro antiguo que tus hermanos etíopes valoran mucho. Disfruta lo que coincide con '
  'la Biblia (Dios es justo, el juicio viene, el Mesías reinará) y pesa todo lo demás con la '
  'Escritura, como hacían los de Berea (Hechos 17:11).',
  'Señor, dame hambre de conocerte y sabiduría para distinguir. Que todo lo que lea me acerque a '
  'Jesús, tu Hijo, el verdadero Hijo del Hombre. Amén.',
  ['fe', 'justicia', 'esperanza'], ['Enoc', 'vigilantes', 'Hijo del Hombre', 'canon etíope'],
  ['curiosidad', 'confusión'])

libro('jubileos', 'Jubileos', 'Génesis y Éxodo contados por un ángel', 50,
  NOTA_CANON + 'Jubileos se escribió en hebreo hacia el año 160 antes de Cristo, en tiempos de los '
  'Macabeos. En Qumrán se encontraron unas quince copias en hebreo, señal de que era muy leído. El '
  'libro completo solo se conservó en ge\'ez. Solo la Iglesia etíope (y los judíos beta Israel de '
  'Etiopía) lo tienen como Escritura.',
  'Escribe todas las palabras que te declaro en este monte.',
  'En el monte Sinaí, un ángel le dicta a Moisés la historia del mundo desde la creación hasta la '
  'salida de Egipto. Es Génesis y la primera parte de Éxodo contados otra vez, con detalles que la '
  'Biblia no tiene, todo medido en "jubileos", períodos de 49 años.',
  'Es una "Biblia reescrita": vuelve a contar la historia sagrada para enseñar a guardar la ley, el '
  'sábado y un calendario de 364 días.',
  'Muchos se preguntan con quién se casaron Caín y Set, o por qué Dios mandó el diluvio. Jubileos '
  'trata de responder esas preguntas, pero a veces inventa lo que la Biblia calla.',
  'Jubileos muestra el amor de los judíos piadosos por la ley de Dios y su miedo a mezclarse con los '
  'paganos. Pero también enseña cosas que la Biblia común no enseña: que los patriarcas ya guardaban '
  'las fiestas de Moisés, que el calendario lunar es pecado o los nombres de las esposas de Adán y '
  'sus hijos. El Nuevo Testamento nunca lo cita.',
  'Léelo con la Biblia abierta al lado. Compara lo que dice Génesis con lo que añade Jubileos, y '
  'quédate con lo que la Escritura enseña claramente. Lo que Jubileos añade es tradición antigua, no '
  'palabra segura.',
  'Señor, gracias por tu ley y por la historia de tu pueblo. Ayúdame a guardar tu palabra con amor, '
  'no con miedo, y a encontrar en Jesús el cumplimiento de todo. Amén.',
  ['obediencia', 'fe'], ['Jubileos', 'Moisés', 'calendario', 'ley'], ['legalismo', 'curiosidad'])

libro('1meqabyan', '1 Meqabyan', 'Los mártires que no adoraron ídolos', 36,
  NOTA_CANON + 'Los libros de Meqabyan son propios de Etiopía: no son los libros de los Macabeos que '
  'tienen los católicos, aunque llevan un nombre parecido. Se conocen solo en ge\'ez. No se sabe '
  'quién los escribió ni cuándo; muchos estudiosos piensan que son de los primeros siglos después '
  'de Cristo, con tradiciones más antiguas.',
  'Seas rey o gobernante, ¿quién eres tú? ¿No es Dios quien te creó?',
  'Un rey orgulloso llamado Tsirusaydan obliga a todos a adorar sus ídolos. Los cinco hijos de un '
  'hombre de la tribu de Benjamín llamado Macabeo se niegan y mueren como mártires en el fuego. '
  'Después el libro repasa '
  'la historia de Israel para enseñar que Dios castiga el orgullo y premia la fidelidad.',
  'Es un libro de historia y de sermones: cuenta el martirio de los hijos de Macabeo y luego habla a '
  'reyes, poderosos e Israel sobre la justicia de Dios y la resurrección.',
  'En un mundo que presiona para que dobles la rodilla ante otros "dioses", este libro pregunta: '
  '¿a quién le vas a ser fiel?',
  'El mensaje central coincide con la Biblia: hay un solo Dios, los ídolos no son nada, el orgullo '
  'de los reyes termina en polvo y los justos resucitarán. Recuerda a Daniel y sus amigos ante '
  'Nabucodonosor. Pero los personajes y muchos detalles no aparecen en la Biblia común ni en la '
  'historia conocida, por eso las demás iglesias no lo cuentan como Escritura.',
  'Léelo como un llamado a la fidelidad. Cuando una historia no tenga apoyo en la Biblia, quédate con '
  'la enseñanza que sí lo tiene: "Es necesario obedecer a Dios antes que a los hombres" (Hechos 5:29).',
  'Señor, dame la valentía de los que no se doblaron ante los ídolos. Que te sea fiel en lo pequeño '
  'y en lo grande, y que espere la resurrección. Amén.',
  ['fe', 'obediencia', 'miedo'], ['mártires', 'idolatría', 'resurrección'], ['presión', 'idolatría'])

libro('2meqabyan', '2 Meqabyan', 'El rey que se arrepintió y la resurrección', 21,
  NOTA_CANON + '2 Meqabyan es otro libro propio de Etiopía, distinto de los Macabeos griegos. Solo se '
  'conoce en ge\'ez y no se sabe con certeza cuándo se escribió.',
  'Hoy eres hombre, y mañana tierra y ceniza: ¿por qué te enalteces?',
  'Cuenta de un Macabeo de Moab que atacó a Israel y luego se arrepintió y honró al Dios de Israel. '
  'Después el libro predica contra el orgullo de los reyes y dedica muchos capítulos a defender la '
  'resurrección de los muertos con ejemplos de la naturaleza.',
  'Es sobre todo un libro de enseñanza: arrepentimiento, humildad y esperanza de la resurrección.',
  'Muchos viven como si esta vida fuera todo y nunca fueran a dar cuentas a Dios.',
  'Su defensa de la resurrección se parece a la de Pablo: el grano de trigo que muere y da fruto '
  '(1 Corintios 15:36-38; Juan 12:24). Esa esperanza sí es enseñanza clara de la Biblia. Los detalles '
  'históricos del libro, en cambio, no tienen apoyo fuera de Etiopía.',
  'Léelo para recordar que eres polvo y que Dios te va a levantar. Busca en la Biblia las promesas '
  'de la resurrección y deja que este libro te las recuerde.',
  'Señor, hoy soy hombre y mañana polvo. Quita mi orgullo y lléname de la esperanza de la '
  'resurrección que me diste en Jesús. Amén.',
  ['arrepentimiento', 'esperanza'], ['resurrección', 'humildad', 'arrepentimiento'],
  ['orgullo', 'miedo a la muerte'])

libro('3meqabyan', '3 Meqabyan', 'Confiar en Dios como Job', 10,
  NOTA_CANON + '3 Meqabyan es el más corto de los tres libros de Meqabyan, propio de Etiopía y '
  'conservado solo en ge\'ez. Es casi todo exhortación.',
  'Los que confían en Dios no tendrán miedo ni espanto.',
  'Es un sermón contra el diablo y a favor de la confianza en Dios: recuerda a Job, llama a pensar '
  'en el día de la muerte y vuelve a defender la resurrección.',
  'Es una exhortación: anima a resistir al tentador, a recordar que somos polvo y a confiar en el '
  'Dios que creó y salva.',
  'Todos enfrentamos la tentación, el miedo a la muerte y momentos en que no entendemos lo que '
  'Dios hace.',
  'Su mensaje es muy parecido al de la Biblia: el diablo es enemigo del ser humano, Job venció '
  'confiando en Dios (Santiago 5:11) y Dios levantará a los muertos. El libro no añade doctrinas '
  'raras, pero las demás iglesias no lo tienen por Escritura.',
  'Léelo en voz alta como un sermón antiguo. Cada vez que mencione a Job o a David, ve a esos '
  'pasajes en la Biblia y deja que confirmen lo que dice.',
  'Señor, como Job, quiero confiar en ti en medio de la prueba. Líbrame del enemigo y dame paz ante '
  'la muerte. Amén.',
  ['fe', 'miedo'], ['Job', 'tentación', 'confianza'], ['miedo', 'tentación'])

libro('4baruc', '4 Baruc', 'Los higos de Abimelec y el regreso de Babilonia', 9,
  NOTA_CANON + '4 Baruc, también llamado "Paralipómenos de Jeremías" o "El resto de las palabras de '
  'Baruc", se escribió hacia el año 120 después de Cristo, probablemente por un judío que luego '
  'recibió retoques cristianos. Se conserva en griego y en ge\'ez.',
  'Abimelec durmió sesenta y seis años, y los higos seguían frescos.',
  'Cuando Babilonia va a destruir Jerusalén, Dios esconde los vasos del templo. Abimelec, el siervo '
  'etíope que salvó a Jeremías, se queda dormido 66 años bajo un árbol y despierta con sus higos '
  'frescos: una señal de que Dios cuidará a su pueblo. Al final, Jeremías guía el regreso de '
  'Babilonia.',
  'Es una historia que continúa el libro de Jeremías, con un mensaje de esperanza y de resurrección.',
  'Cuando todo se destruye, uno se pregunta si Dios se olvidó de su pueblo.',
  'Abimelec es el Ebed-melec de Jeremías 38-39, el etíope que sacó al profeta del pozo y a quien '
  'Dios prometió salvar. Por eso este libro es muy querido en Etiopía. La historia de los higos y del '
  'sueño de 66 años no está en la Biblia, pero su mensaje (Dios guarda a los fieles y los levantará) '
  'sí.',
  'Lee primero Jeremías 38-39 para conocer a Ebed-melec. Luego disfruta esta historia como un '
  'recuerdo antiguo de que Dios no olvida a los que lo sirven.',
  'Señor, tú no olvidaste a Ebed-melec el etíope. Gracias porque tampoco me olvidas a mí. Guárdame '
  'hasta el día en que despierte en tu presencia. Amén.',
  ['esperanza', 'fe'], ['Abimelec', 'Ebed-melec', 'Jeremías', 'exilio'], ['desesperanza'])

libro('2esdras', '2 Esdras', 'Las preguntas de Esdras sobre el mal', 16,
  NOTA_CANON + 'Este libro (llamado 4 Esdras en otras tradiciones y "Ezra Sutuel" en Etiopía) se '
  'escribió hacia el año 100 después de Cristo, después de que los romanos destruyeron Jerusalén. '
  'Los capítulos 1-2 y 15-16 son añadidos cristianos posteriores. Estaba en la Biblia del Oso de '
  'Casiodoro de Reina (1569) como libro apócrifo.',
  '¿Por qué entregaste a tu pueblo en manos de los que te odian?',
  'Esdras, triste por la destrucción de Jerusalén, discute con el ángel Uriel: ¿por qué sufre el '
  'pueblo de Dios mientras los paganos prosperan? Luego recibe siete visiones: una mujer que llora, '
  'un águila, un hombre que sube del mar y la restauración de las Escrituras.',
  'Es un libro apocalíptico, como Daniel y Apocalipsis: preguntas honestas a Dios y visiones del fin.',
  'Todos hemos preguntado alguna vez por qué Dios permite el sufrimiento.',
  'Las preguntas de Esdras se parecen a las de Job y Habacuc. Las respuestas del ángel insisten en '
  'que Dios es justo aunque no lo entendamos y que el mundo nuevo vendrá. Algunas enseñanzas (como '
  'que muy pocos se salvarán) son más duras que las del Nuevo Testamento. El libro no se cita en la '
  'Biblia común.',
  'Si tienes preguntas difíciles para Dios, este libro te da permiso para hacerlas. Pero busca las '
  'respuestas finales en Jesús, que venció el mal en la cruz.',
  'Señor, tengo preguntas que no entiendo. Te las traigo con honestidad, como Esdras. Ayúdame a '
  'confiar en ti mientras espero tu respuesta. Amén.',
  ['fe', 'tristeza', 'esperanza'], ['el mal', 'sufrimiento', 'visiones'], ['dudas', 'dolor'])

libro('1esdras', '1 Esdras', 'El regreso del exilio y la verdad que vence', 9,
  NOTA_CANON + '1 Esdras (llamado Ezra Kali en Etiopía, y 3 Esdras en la Vulgata latina) es una '
  'versión griega de la historia que cuentan 2 Crónicas 35-36, Esdras y Nehemías 8, escrita en el '
  'siglo II antes de Cristo. Lo tiene la Iglesia ortodoxa; los católicos y protestantes no.',
  'La verdad es grande y más fuerte que todo.',
  'Repite la historia de la Pascua de Josías, la caída de Jerusalén, el regreso de Babilonia y la '
  'reconstrucción del templo. Lo nuevo es un concurso entre tres guardias del rey Darío: ¿qué es lo '
  'más fuerte, el vino, el rey o las mujeres? Zorobabel gana diciendo que la verdad es lo más '
  'fuerte.',
  'Es un libro de historia paralelo a Esdras y Nehemías, con la famosa historia de los tres guardias.',
  'Vivimos rodeados de cosas que parecen poderosas: el dinero, el placer, el poder.',
  'Casi todo el libro coincide con la Biblia común. La historia de los tres guardias (capítulos 3-4) '
  'es la parte nueva, y su conclusión es muy bíblica: la verdad viene de Dios y permanece para '
  'siempre. Hay algunas diferencias en el orden de los reyes persas con el libro de Esdras.',
  'Léelo junto con Esdras y Nehemías. Cuando llegues a la historia de los tres guardias, pregúntate '
  'qué es lo más fuerte en tu vida.',
  'Señor, tú eres la verdad. Que no me dominen el vino, el poder ni el deseo, sino tu verdad que '
  'permanece para siempre. Amén.',
  ['fe', 'obediencia'], ['verdad', 'Zorobabel', 'templo', 'exilio'], ['idolatría', 'poder'])

libro('tobias', 'Tobías', 'Un ángel en el camino de una familia', 14,
  NOTA_CANON + 'Tobías (o Tobit) se escribió hacia el año 200 antes de Cristo, en arameo o hebreo; en '
  'Qumrán aparecieron fragmentos. Lo tienen los católicos, los ortodoxos y la Iglesia etíope. Los '
  'protestantes lo consideran apócrifo: Casiodoro de Reina lo incluyó en la Biblia del Oso como '
  'libro para edificación, no para doctrina.',
  'Bendice al Señor Dios en todo tiempo, y pídele que dirija tus caminos.',
  'Tobit, un judío fiel en el exilio, se queda ciego. Al mismo tiempo, Sara, una joven, sufre porque '
  'un demonio mata a cada esposo en la noche de bodas. Dios envía al ángel Rafael, disfrazado, para '
  'acompañar a Tobías, hijo de Tobit, en un viaje donde Sara es liberada, se casa con Tobías y Tobit '
  'recupera la vista.',
  'Es una novela piadosa sobre la oración, la limosna, el matrimonio y el cuidado de Dios.',
  'Muchas familias sufren en silencio y se preguntan si Dios escucha sus oraciones.',
  'Tobías enseña cosas buenas que la Biblia también enseña: honrar a los padres, dar a los pobres, '
  'orar en la angustia, casarse en el Señor. Pero tiene detalles que causan dudas: el ángel miente '
  'sobre su identidad, el humo de un hígado de pescado ahuyenta al demonio y la limosna "limpia de '
  'todo pecado" (12:9), algo que la Biblia común no enseña: solo Cristo limpia el pecado.',
  'Disfruta la historia y aprende de la fe de esta familia. Cuando algo choque con la Biblia, como '
  'la limosna que perdona pecados, quédate con la Escritura: "la sangre de Jesucristo nos limpia de '
  'todo pecado" (1 Juan 1:7).',
  'Señor, bendice a mi familia. Escucha nuestras oraciones como escuchaste a Tobit y a Sara, y '
  'acompáñanos en el camino. Amén.',
  ['fe', 'tristeza', 'amor'], ['Tobías', 'Rafael', 'oración', 'familia'], ['enfermedad', 'tristeza'])

libro('judit', 'Judit', 'Una viuda valiente salva a su pueblo', 16,
  NOTA_CANON + 'Judit se escribió hacia el siglo II antes de Cristo. Lo tienen los católicos, los '
  'ortodoxos y la Iglesia etíope; los protestantes lo consideran apócrifo. Los nombres y fechas no '
  'cuadran con la historia (Nabucodonosor nunca reinó sobre los asirios en Nínive), por eso muchos '
  'lo leen como una historia con enseñanza, no como un relato exacto.',
  'Dios no es como un hombre, para dejarse amenazar.',
  'El general Holofernes sitia la ciudad judía de Betulia. Los jefes de la ciudad le dan a Dios cinco '
  'días para salvarlos. Judit, una viuda piadosa, los reprende, ora y entra sola al campamento '
  'enemigo. Allí corta la cabeza de Holofernes y el ejército huye.',
  'Es una historia de fe y valentía, con una oración y un cántico de victoria.',
  'Cuando la situación parece perdida, es fácil ponerle condiciones a Dios o rendirse.',
  'Judit recuerda a Débora y a Jael (Jueces 4-5) y a Ester: Dios usa a una mujer para salvar a su '
  'pueblo. Su reprensión a los jefes ("no pongan a prueba al Señor") es muy bíblica. Pero el libro '
  'aprueba que Judit engañe con mentiras y con su belleza, algo que el lector debe pesar con '
  'cuidado.',
  'Aprende de la oración de Judit y de su confianza. Y recuerda que la verdadera victoria de Dios vino '
  'por medio de Jesús, que venció sin mentiras ni espada.',
  'Señor, cuando todo parezca perdido, no quiero ponerte condiciones. Dame la fe y el valor de Judit '
  'para confiar en ti. Amén.',
  ['fe', 'miedo'], ['Judit', 'valentía', 'oración'], ['miedo', 'desesperanza'])

libro('ester', 'Adiciones a Ester', 'Las oraciones que faltan en Ester', 10,
  NOTA_CANON + 'El libro de Ester en hebreo nunca menciona a Dios. La versión griega, hecha hacia el '
  'año 100 antes de Cristo, le añadió seis pasajes (unos 107 versículos): sueños, cartas del rey y '
  'oraciones. La Iglesia etíope y los católicos los leen como parte de Ester; los protestantes no.',
  'Señor, rey nuestro, tú eres el único; ayúdame, que estoy sola.',
  'Las adiciones cuentan el sueño de Mardoqueo sobre dos dragones, copian las cartas del rey contra '
  'los judíos y a favor de ellos, y sobre todo ponen en boca de Mardoqueo y Ester oraciones llenas '
  'de fe antes de que Ester se presente ante el rey.',
  'Son añadidos que hacen explícito lo que el Ester hebreo deja escondido: que Dios estaba detrás de '
  'todo.',
  'A veces Dios parece ausente de nuestra historia, como en el Ester hebreo.',
  'Las adiciones no cambian la historia de Ester, solo la explican con oraciones y sueños. Son '
  'hermosas, pero muestran algo importante: el Ester hebreo enseña que Dios obra aun cuando no se '
  'le nombra. Las dos lecturas pueden enriquecer.',
  'Lee primero Ester en tu Biblia. Luego lee las oraciones de Mardoqueo y Ester (capítulos 4 de las '
  'adiciones) y úsalas como modelo para orar cuando tengas miedo.',
  'Señor, como Ester, estoy ante algo que me da miedo. Tú eres mi único rey. Pon palabras sabias en '
  'mi boca y obra aunque no te vea. Amén.',
  ['miedo', 'fe', 'soledad'], ['Ester', 'Mardoqueo', 'oración'], ['miedo', 'soledad'])

libro('sabiduria', 'Sabiduría', 'La sabiduría que viene de Dios', 19,
  NOTA_CANON + 'Sabiduría (o Sabiduría de Salomón) se escribió en griego en Alejandría de Egipto, en '
  'el siglo I antes de Cristo, por un judío que habla como si fuera Salomón. Lo tienen católicos, '
  'ortodoxos y la Iglesia etíope; los protestantes lo consideran apócrifo.',
  'Las almas de los justos están en las manos de Dios.',
  'Habla del destino de los justos y los malvados después de la muerte, alaba a la sabiduría como un '
  'reflejo de la gloria de Dios, cuenta cómo Salomón la pidió en oración y repasa el éxodo para '
  'mostrar cómo Dios salvó a Israel y castigó a Egipto.',
  'Es un libro de sabiduría, parecido a Proverbios y Eclesiastés, pero con esperanza clara en la vida '
  'después de la muerte.',
  'Cuando los justos sufren y los malvados prosperan, uno se pregunta si vale la pena ser fiel.',
  'Muchos ven en Sabiduría ideas que el Nuevo Testamento desarrolla: el justo perseguido (Sabiduría '
  '2 recuerda la cruz), la sabiduría como "reflejo de la luz eterna" (7:26, compárese con Hebreos '
  '1:3) y la necedad de la idolatría (Romanos 1). No se cita directamente, pero muchos piensan que '
  'Pablo lo conocía.',
  'Léelo como un libro de sabiduría antigua. Lo que dice sobre la sabiduría, piénsalo en Jesús, en '
  'quien "están escondidos todos los tesoros de la sabiduría" (Colosenses 2:3).',
  'Señor, dame la sabiduría que está junto a tu trono. Que mi alma descanse en tus manos, en la vida '
  'y en la muerte. Amén.',
  ['fe', 'esperanza', 'justicia'], ['sabiduría', 'inmortalidad', 'éxodo'], ['injusticia', 'dudas'])

libro('eclesiastico', 'Eclesiástico', 'Los consejos de Jesús ben Sirá', 51,
  NOTA_CANON + 'Eclesiástico (o Sirácides) lo escribió en hebreo un maestro de Jerusalén llamado '
  'Jesús hijo de Sirá, hacia el año 180 antes de Cristo. Su nieto lo tradujo al griego en Egipto. Se '
  'han encontrado partes en hebreo en El Cairo, Qumrán y Masada. Lo tienen católicos, ortodoxos y '
  'la Iglesia etíope; los protestantes lo consideran apócrifo.',
  'Toda sabiduría viene del Señor y está con él para siempre.',
  'Son consejos para la vida diaria: el temor de Dios, los padres, la lengua, el dinero, la amistad, '
  'el trabajo, la mujer, los médicos y la muerte. Termina con un gran elogio de los héroes de Israel, '
  'de Enoc a Simón el sumo sacerdote.',
  'Es el libro más largo de los apócrifos, parecido a Proverbios.',
  'Todos necesitamos consejos prácticos para vivir con sabiduría cada día.',
  'Muchos de sus consejos coinciden con Proverbios y con Santiago (cuidar la lengua, no confiar en las '
  'riquezas, perdonar). Algunas frases sobre las mujeres o los esclavos reflejan la cultura de su '
  'tiempo y no el corazón de Cristo. Y en un lugar dice que la limosna expía pecados (3:30), algo que '
  'solo hace la sangre de Jesús.',
  'Léelo poco a poco, un capítulo por día, como Proverbios. Quédate con lo que la Biblia confirma y '
  'deja lo que es solo cultura antigua.',
  'Señor, toda sabiduría viene de ti. Enséñame a temerte, a cuidar mi lengua y a vivir con '
  'sabiduría en lo pequeño de cada día. Amén.',
  ['obediencia', 'fe'], ['sabiduría', 'consejos', 'temor de Dios'], ['necedad'])

libro('baruc', 'Baruc', 'Confesión en el exilio y consuelo para Jerusalén', 5,
  NOTA_CANON + 'Baruc se presenta como obra del secretario del profeta Jeremías, escrita en Babilonia. '
  'La mayoría de los estudiosos piensan que se compuso más tarde, entre los siglos II y I antes de '
  'Cristo. Lo tienen católicos, ortodoxos y la Iglesia etíope; los protestantes lo consideran '
  'apócrifo.',
  'Quítate, Jerusalén, el vestido de luto, y vístete de la gloria de Dios para siempre.',
  'Los exiliados en Babilonia confiesan sus pecados, alaban la sabiduría que Dios dio a Israel en la '
  'ley y consuelan a Jerusalén con la promesa de que sus hijos volverán.',
  'Es un libro de oración y consuelo, muy parecido a Daniel 9 y a Isaías 40-66.',
  'Cuando sufrimos las consecuencias de nuestros pecados, necesitamos confesar y oír consuelo.',
  'La confesión de Baruc (1:15-3:8) es muy parecida a la oración de Daniel 9, y el consuelo final '
  'recuerda a Isaías 40 y 60. No enseña nada que la Biblia común no enseñe; por eso es fácil de leer '
  'con provecho.',
  'Usa la confesión de Baruc como modelo para tu propia oración de arrepentimiento, y luego deja que '
  'el capítulo 5 te consuele.',
  'Señor, hemos pecado y tú eres justo. Pero tú también consuelas. Quítame el luto y vísteme de tu '
  'gloria. Amén.',
  ['arrepentimiento', 'esperanza', 'tristeza'], ['exilio', 'confesión', 'consuelo'],
  ['culpa', 'tristeza'])

libro('carta', 'Carta de Jeremías', 'Los ídolos no son dioses', 1,
  NOTA_CANON + 'La Carta de Jeremías se presenta como una carta del profeta a los judíos que iban '
  'deportados a Babilonia. Probablemente es del siglo IV o III antes de Cristo. Algunas Biblias la '
  'ponen como capítulo 6 de Baruc. Se encontró un fragmento griego en Qumrán.',
  'No les tengan miedo, porque no son dioses.',
  'Es una burla larga contra los ídolos de Babilonia: no se mueven, no hablan, no se defienden, '
  'tienen polvo en la cara y los sacerdotes se roban sus ofrendas.',
  'Es un sermón contra la idolatría, en forma de carta.',
  'Hoy no adoramos estatuas, pero sí ponemos nuestra confianza en cosas que no pueden salvar.',
  'Su mensaje es el mismo de Jeremías 10, Isaías 44 y el Salmo 115: los ídolos tienen boca y no '
  'hablan, tienen ojos y no ven. Está totalmente de acuerdo con la Biblia común, y Jeremías 29 '
  'cuenta que el profeta sí escribió cartas a los deportados en Babilonia.',
  'Cada vez que lea "no son dioses", pregúntate qué cosa en tu vida ocupa el lugar de Dios.',
  'Señor, solo tú eres Dios. Rompe los ídolos de mi corazón y dame confianza solo en ti. Amén.',
  ['fe', 'miedo'], ['idolatría', 'Babilonia'], ['idolatría', 'miedo'])

libro('jovenes', 'Cántico de los tres jóvenes', 'Alabanza en medio del horno', 1,
  NOTA_CANON + 'El Cántico de los tres jóvenes (con la Oración de Azarías) es una adición griega a '
  'Daniel 3, de los siglos II-I antes de Cristo. Se lee entre Daniel 3:23 y 3:24. La Iglesia etíope '
  'y los católicos lo leen como parte de Daniel.',
  'Bendito eres, Señor, Dios de nuestros padres, digno de alabanza.',
  'Azarías (Abed-nego) ora dentro del horno confesando los pecados de Israel; luego un ángel aparta '
  'las llamas y los tres jóvenes cantan un largo himno invitando a toda la creación a bendecir a '
  'Dios.',
  'Es una oración y un himno, que la Iglesia ha cantado por siglos.',
  'Cuando estamos en el "horno" de la prueba, cuesta alabar.',
  'Completa la historia de Daniel 3 sin contradecirla: en el Daniel hebreo, Nabucodonosor ve a un '
  'cuarto hombre en el fuego; aquí se dice que un ángel bajó al horno. El himno se parece al Salmo '
  '148, que también llama a toda la creación a alabar a Dios.',
  'Lee Daniel 3 en tu Biblia y luego este cántico. Úsalo como alabanza cuando estés pasando por '
  'fuego.',
  'Señor, aun en el horno te bendigo. Que todas tus obras te alaben, y también yo. Amén.',
  ['fe', 'esperanza'], ['alabanza', 'Daniel', 'horno de fuego'], ['prueba'])

libro('susana', 'Susana', 'Una mujer inocente y un juez joven', 1,
  NOTA_CANON + 'Susana es una adición griega a Daniel (a veces capítulo 13), de los siglos II-I antes '
  'de Cristo. La tienen católicos, ortodoxos y la Iglesia etíope.',
  'Prefiero caer en manos de ustedes sin culpa, que pecar contra el Señor.',
  'Dos ancianos jueces intentan forzar a Susana, una mujer fiel. Ella se niega y ellos la acusan '
  'falsamente de adulterio. Cuando la llevan a morir, el joven Daniel interroga a los acusadores por '
  'separado y prueba que mienten.',
  'Es una historia corta de justicia, como un caso de detectives.',
  'Muchos sufren acusaciones falsas o abuso de poder, y sienten que nadie los defiende.',
  'Enseña algo muy bíblico: Dios defiende al inocente y aborrece el falso testimonio (Éxodo 20:16; '
  'Deuteronomio 19:15-19). Daniel aparece como joven sabio, como en Daniel 1.',
  'Si sufres una injusticia, ora como Susana y confía en el Dios que ve lo secreto. Y si tienes '
  'autoridad, nunca la uses para abusar.',
  'Señor, tú conoces lo secreto. Defiende a los inocentes, y guárdame de acusar o de abusar de mi '
  'poder. Amén.',
  ['justicia', 'fe'], ['Susana', 'Daniel', 'falso testimonio'], ['injusticia', 'abuso'])

libro('bel', 'Bel y el dragón', 'Daniel contra los ídolos de Babilonia', 1,
  NOTA_CANON + 'Bel y el dragón es otra adición griega a Daniel (a veces capítulo 14), de los siglos '
  'II-I antes de Cristo. La tienen católicos, ortodoxos y la Iglesia etíope.',
  'Tú, Señor, te acordaste de mí y no abandonaste a los que te aman.',
  'Daniel demuestra que el ídolo Bel no come las ofrendas (los sacerdotes entraban de noche) y mata a '
  'un dragón que adoraban. Lo echan al foso de los leones, y el profeta Habacuc le lleva comida.',
  'Son dos historias cortas que se burlan de la idolatría.',
  'Mucha gente cree en cosas porque otros las creen, sin comprobar si son verdad.',
  'Su mensaje es el de la Biblia: los ídolos no viven, el Dios de Daniel sí (Daniel 6:26). Pero tiene '
  'detalles que no cuadran con el Daniel hebreo, como un segundo foso de leones de seis días.',
  'Usa la astucia de Daniel: examina lo que te dicen, como el que puso ceniza en el piso.',
  'Señor, tú eres el Dios vivo. Dame ojos para ver el engaño y fe para no adorar nada más que a ti. '
  'Amén.',
  ['fe', 'justicia'], ['Daniel', 'idolatría', 'Bel'], ['engaño', 'idolatría'])

libro('manases', 'Oración de Manasés', 'El arrepentimiento del peor rey', 1,
  NOTA_CANON + 'La Oración de Manasés es una oración breve, probablemente del siglo II o I antes de '
  'Cristo, puesta en boca del rey Manasés cuando estaba preso en Babilonia (2 Crónicas 33:12-13). La '
  'Iglesia etíope la tiene en su Biblia; Casiodoro de Reina la incluyó entre los apócrifos.',
  'He pecado, Señor, he pecado, y conozco mis maldades.',
  'Manasés, el rey de Judá que llenó Jerusalén de ídolos y de sangre, se humilla en la cárcel y pide '
  'perdón a Dios, confiando en su gran misericordia.',
  'Es una oración de arrepentimiento, de solo quince versículos.',
  'Muchos piensan que han pecado demasiado para ser perdonados.',
  '2 Crónicas 33:12-13 dice que Manasés oró en la cárcel y que Dios lo escuchó, pero no da las '
  'palabras. Esta oración las imagina. Su enseñanza es completamente bíblica: Dios perdona al que se '
  'arrepiente de corazón.',
  'Si sientes que tu pecado es demasiado grande, ora estas palabras despacio y recuerda que Dios '
  'perdonó a Manasés.',
  'Señor, he pecado, y conozco mis maldades. Pero tú eres el Dios de los que se arrepienten. '
  'Perdóname según tu gran misericordia. Amén.',
  ['culpa', 'arrepentimiento', 'perdon'], ['Manasés', 'arrepentimiento', 'misericordia'],
  ['culpa', 'vergüenza'])

libro('salmo151', 'Salmo 151', 'David, el pastor pequeño', 1,
  NOTA_CANON + 'El Salmo 151 está en la Biblia griega y en la etíope, al final del libro de los '
  'Salmos. En Qumrán apareció una versión hebrea más larga. Los protestantes y los católicos no lo '
  'cuentan entre los Salmos.',
  'Yo era pequeño entre mis hermanos, y el menor en la casa de mi padre.',
  'David cuenta cómo era el más pequeño, pastoreaba las ovejas, hacía instrumentos para alabar a Dios '
  'y fue ungido por Samuel. Luego venció al gigante Goliat con su propia espada.',
  'Es un salmo corto que resume la historia de David en 1 Samuel 16-17.',
  'Muchos se sienten pequeños, olvidados o menos que sus hermanos.',
  'Todo lo que dice coincide con 1 Samuel 16-17: Dios escoge al pequeño, mira el corazón y no la '
  'apariencia, y le da la victoria sobre el gigante. Es una hermosa conclusión del libro de los '
  'Salmos, que empieza con el justo como árbol plantado y termina con el pastor que alaba.',
  'Si te sientes el más pequeño, recuerda que Dios escogió a David así. Lee 1 Samuel 16:7: "Dios mira '
  'el corazón".',
  'Señor, aunque me sienta pequeño, tú me ves. Úsame como usaste a David, y que mi victoria sea para '
  'tu gloria. Amén.',
  ['fe', 'soledad'], ['David', 'Goliat', 'humildad'], ['inseguridad'])
