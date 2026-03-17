import requests
from bs4 import BeautifulSoup
import csv
# from time import sleep
from typing import TypedDict

class Answer(TypedDict):
  id: int
  answer: str

class Question(TypedDict):
  id: int
  question: str
  answers: list[Answer]

def getData(medication: str) -> list[Question] | None:
  questionsPageResponse = requests.get(f'https://www.doctoralia.com.br/medicamentos/{medication.lower()}/perguntas')

  if (questionsPageResponse.status_code != 200):
    print("Ocorreu um erro na requisição para a página de perguntas ou esse medicamento não existe na fonte.")
    return

  soap = BeautifulSoup(questionsPageResponse.content, 'html.parser')
  pagination = soap.find_all('li', class_='page-item')
  
  if (pagination == []):
    print("Esse medicamento não possui nenhuma pergunta.")
    return

  pageQuantity = pagination[-2].find("a")

  if (pageQuantity == None):
    print("Não foi possível acessar os índices de paginação.")
    return

  pageQuantity = int(pagination[-2].get_text(strip=True))
  
  result: list[Question] = []
  questionsCount = 0
  answersCount = 0

  for i in range(1, pageQuantity + 1):
    questionsPageResponse = requests.get(f'https://www.doctoralia.com.br/medicamentos/{medication}/perguntas/{i}')
    # sleep(1)

    if (questionsPageResponse.status_code != 200):
      print(f"Ocorreu um erro na requisição para a página /perguntas/{i}.")
      return
    
    print(f"Obtendo dados da página /medicamentos/{medication}/perguntas/{i}")

    soap = BeautifulSoup(questionsPageResponse.content, 'html.parser')
    questionsUrls = [questionUrl['href'] for questionUrl in soap.find_all('a', class_='text-body')]

    if (questionsUrls):
      for questionUrl in questionsUrls:
        medicationQuestionPageResponse = requests.get(str(questionUrl))
        # sleep(1)

        if (medicationQuestionPageResponse.status_code != 200):
          print(f"Ocorreu um erro na requisição para a página do medicamento {medication}")
          return
        
        soap = BeautifulSoup(medicationQuestionPageResponse.content, 'html.parser')

        questionLabel = soap.find('div', class_='doctor-question-body')

        if (questionLabel == None):
          print("Não foi possível extrair a pergunta.")
          return 
        
        questionLabel = questionLabel.getText(strip=True).replace(';', ',')

        questionAnswers = soap.find_all('div', class_="doctor-answer-content")
        answers: list[Answer] = []

        if (questionAnswers):
          for questionAnswer in questionAnswers:
            questionAnswer.find('div')

            if questionAnswer.find('div') == None:
              print("Não foi possível extrair resposta.")
              return
            
            questionAnswer = questionAnswer.getText(strip=True).replace(';', ',')
            answers.append({"id": answersCount, "answer": str(questionAnswer)})
            answersCount += 1

        result.append({"id": questionsCount, "question": str(questionLabel), "answers": answers})
        questionsCount += 1

  return result

def createDataset(data: list[Question], medication: str):
  with open(f'{medication}-questions.csv', "w", encoding="utf-8", newline="") as qFile, \
    open(f'{medication}-answers.csv', "w", encoding="utf-8", newline="") as aFile:

    questionsWriter = csv.writer(qFile, delimiter=";")
    answersWriter = csv.writer(aFile, delimiter=";")

    questionsWriter.writerow(["id", "questions"])
    answersWriter.writerow(["id", "questionId", "answer"])

    for question in data:
      questionId = question["id"]
      questionText = question["question"]
      questionsWriter.writerow([questionId, questionText])

      for answer in question["answers"]:
        answerId = answer["id"]
        answerText = answer["answer"]
        answersWriter.writerow([answerId, questionId, answerText])

def main():
  medication = input("Insira o nome do medicamento: ")
  data = getData(medication)

  if (data):
    createDataset(data, medication)
    print(f"CSV gerados: {medication}-questions.csv e {medication}-answers.csv")

if __name__ == '__main__':
  main()