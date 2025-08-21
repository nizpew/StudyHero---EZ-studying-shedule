## Descrição do App

**StudyHero** é uma ferramenta de gerenciamento de estudos que ajuda os usuários a organizar e revisar seus conteúdos de aprendizado de forma eficiente. Ele utiliza um ciclo de matérias para guiar o usuário em suas sessões de estudo, garantindo que revisões sejam programadas com base no progresso individual. O aplicativo registra o histórico de estudos e as revisões futuras, permitindo que os usuários acompanhem seu desempenho e se mantenham motivados.

### Funcionalidades Principais:
- **Ciclo de Estudo**: O aplicativo segue um ciclo predefinido de matérias, incluindo Tecnologia da Informação, Português, Matemática, Estatística, Conhecimentos Bancários, e Atualidades.
- **Revisões Programadas**: As revisões são agendadas automaticamente com base em blocos de estudo concluídos, utilizando um sistema de offsets para determinar quando cada revisão deve ocorrer.
- **Histórico de Estudos**: O aplicativo mantém um registro do que foi estudado e das revisões realizadas, permitindo que os usuários visualizem seu progresso ao longo do tempo.
- **Interatividade**: O usuário é questionado se completou o bloco de estudo atual, promovendo um engajamento ativo no processo de aprendizado.
------
- ## Screenshots





<img width="737" height="166" alt="image" src="https://github.com/user-attachments/assets/99acd2c1-30d1-46d3-a97e-c31f4e09f0ee" />


------


<img width="884" height="658" alt="image" src="https://github.com/user-attachments/assets/66441ca6-73b6-409b-b9fb-8492056f9d25" />




------

Armazena num json externo 
<img width="239" height="52" alt="image" src="https://github.com/user-attachments/assets/9aa9923a-cac2-4b0b-8e4e-2bf45c8537da" />

---

## README

# StudyHero

This is a simple application for managing your studies and reviews. It is developed in Python and uses a JSON file to store progress data.

## Installation

1. **Clone the repository**:
   ```bash
   git clone <REPOSITORY_URL>
   cd <REPOSITORY_NAME>
   ```

2. **Install dependencies** (if necessary):
   This application does not have any external dependencies beyond standard Python.

## Usage

1. **Run the application**:
   To start the application, execute the following command in the terminal:
   ```bash
   python app.py
   ```

2. **Interaction**:
   - The application will inform you of the next study block.
   - You will be asked if you completed the current block. Respond with "s" for yes or "n" for no.
   - The application will record your progress and schedule future reviews as needed.

## Data Structure

Study data is stored in a file called `study_data.json`, which contains the following information:
- `history`: List of completed study blocks.
- `future_reviews`: List of scheduled reviews.
- `times_completed`: Counter of how many times blocks have been completed.

## Example Output

At the end of each session, the application will display a table with the study history and future reviews, allowing you to visualize your progress.

```
📊 Study and Future Review Table:
Position | Subject                        | Type
-------------------------------------------------------
1       | Information Technology          | Study
2       | Portuguese / Writing           | Today's Review
3       | Mathematics                    | D+1
...
```

## Contributions

Contributions are welcome! Feel free to open an issue or submit a pull request.

## License

This project is licensed under the MIT License. See the `LICENSE` file for more details.
