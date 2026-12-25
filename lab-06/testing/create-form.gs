function createPcBuddyForm() {
  var f = FormApp.create('PC Buddy — тест застосунку');
  f.setDescription('Ми перевіряємо застосунок, а не вас — помилок не буває.\n\nПотрібен комп’ютер або ноутбук. Кожне завдання відкривайте за посиланням у новій вкладці. Перед початком завдання запустіть секундомір на телефоні, зупиніть — коли виконали або вирішили здатися.\n\nПід час роботи кажіть уголос, що бачите, що шукаєте і чого очікуєте. Якщо можете — запишіть екран із голосом (Loom або вбудований запис екрана) і додайте посилання наприкінці.');
  f.setProgressBar(true);
  f.setConfirmationMessage('Дякуємо! Ваші відповіді збережено.');
  f.addTextItem().setTitle('Код учасника').setHelpText('R1, R2, R3 … — код дасть організатор').setRequired(true);
  f.addTextItem().setTitle('Вік').setValidation(FormApp.createTextValidation().requireNumberBetween(10, 99).build());
  f.addMultipleChoiceItem().setTitle('Чи збирали ви колись ПК самостійно?').setChoiceValues(['Так', 'Ні']).setRequired(true);
  f.addMultipleChoiceItem().setTitle('Ваш досвід роботи з комп’ютером').setChoiceValues(['Початковий', 'Середній', 'Впевнений']);
  var tasks = [["T1", "Ви збираєте свій перший ПК, материнську плату вже обрано. Додайте до збірки процесор, який до неї підходить.", "https://plichacha.github.io/uiux-pc-buddy/lab-05/prototype/index.html?shot=1#home", "Завдання виконано, коли внизу з’явилося повідомлення «… додано у „Моя збірка“»."], ["T2", "Ви читаєте урок про процесор. Дізнайтеся, що означає слово «сокет», і продовжте читання.", "https://plichacha.github.io/uiux-pc-buddy/lab-05/prototype/index.html?shot=1#lesson", "Завдання виконано, коли ви прочитали значення слова і повернулися до тексту уроку."], ["T3", "Ви вирішили витратити на комп’ютер 30 000 гривень. Змініть бюджет збірки.", "https://plichacha.github.io/uiux-pc-buddy/lab-05/prototype/index.html?shot=1#home", "Завдання виконано, коли на головному екрані видно «з 30 000 ₴»."]];
  tasks.forEach(function (t) {
    f.addPageBreakItem().setTitle('Завдання ' + t[0]).setHelpText(t[1] + '\n\nВідкрийте: ' + t[2] + '\n\n' + t[3] + ' Ліміт — 2 хвилини.');
    f.addMultipleChoiceItem().setTitle(t[0] + ': чи вдалося виконати самостійно?').setChoiceValues(['Так', 'Ні / здався(лася) / минуло 2 хвилини']).setRequired(true);
    f.addTextItem().setTitle(t[0] + ': скільки часу це зайняло?').setHelpText('Як на секундомірі — хвилини.секунди: 0.15 = 15 с, 1.05 = 1 хв 5 с, 1.5 = 1 хв 50 с. Можна і просто секунди: 15.').setRequired(true)
      .setValidation(FormApp.createTextValidation().setHelpText('Напишіть, наприклад, 0.15, 1.5 або 45').requireTextMatchesPattern('^\\s*\\d{1,3}([.,:]\\d{1,2})?\\s*$').build());
    f.addParagraphTextItem().setTitle(t[0] + ': що думали під час виконання? Де вагались, що було незрозуміло?');
  });
  f.addPageBreakItem().setTitle('Ваші враження (SUS)').setHelpText('Оцініть кожне твердження: 1 — зовсім не згоден(на), 5 — повністю згоден(на).');
  var q = ["Я б хотів(ла) користуватися цим застосунком часто.", "Застосунок надмірно складний.", "Застосунком легко користуватися.", "Мені знадобилася б допомога технічного фахівця, щоб ним користуватися.", "Різні функції застосунку добре поєднані між собою.", "У застосунку забагато непослідовності.", "Більшість людей дуже швидко навчаться ним користуватися.", "Користуватися застосунком дуже незручно.", "Я почувався(лася) впевнено, користуючись застосунком.", "Мені довелося багато чого навчитися, перш ніж почати ним користуватися."];
  q.forEach(function (s, i) {
    f.addScaleItem().setTitle((i + 1) + '. ' + s).setBounds(1, 5).setLabels('Зовсім не згоден(на)', 'Повністю згоден(на)').setRequired(true);
  });
  f.addPageBreakItem().setTitle('Завершення');
  f.addParagraphTextItem().setTitle('Що найбільше сподобалось?');
  f.addParagraphTextItem().setTitle('Чого не вистачило або що заважало?');
  f.addTextItem().setTitle('Посилання на запис екрана (якщо записували)');
  Logger.log('Для респондентів: ' + f.getPublishedUrl());
  Logger.log('Редагування: ' + f.getEditUrl());
}
