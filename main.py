import json

CYCLE = [
    "Tecnologia da Informação",
    "Português / Redação",
    "Matemática",
    "Tecnologia da Informação",
    "Estatística",
    "Português / Redação",
    "Conhecimentos Bancários",
    "Tecnologia da Informação",
    "Atualidades + Inglês",
    "Português / Redação",
    "Tecnologia da Informação",
    "Revisão Geral / Questões"
]

REVIEW_OFFSETS = [1, 7, 30]  # Revisão baseada em blocos concluídos

# Carregar histórico
try:
    with open("study_data.json", "r") as f:
        data = json.load(f)
except:
    data = {"history": [], "future_reviews": []}

# Garantir que o contador exista
if "times_completed" not in data:
    data["times_completed"] = 0

# Determinar próximo bloco do ciclo
last_index = data["history"][-1]["cycle_index"] if data["history"] else -1
next_index = (last_index + 1) % len(CYCLE)
next_subject = CYCLE[next_index]

# Verificar se há revisão imediata (primeira vez estudando a matéria)
first_time = all(entry["subject"] != next_subject for entry in data["history"])
today_review_immediate = first_time

# Mostrar revisões pendentes baseadas em progresso
today_reviews = [r for r in data["future_reviews"] if r["due_index"] == next_index]

if today_review_immediate:
    print(f"🔔 Revisão imediata para hoje: {next_subject}")
elif today_reviews:
    print("🔔 Revisões para este bloco:")
    for r in today_reviews:
        print(f"- {r['subject']} ({r['type']})")
else:
    print("✅ Nenhuma revisão programada para hoje.")

# Pergunta se usuário terminou o bloco atual
done = input(f"\n🔹 Próximo bloco de estudo: {next_subject}\nVocê terminou de estudar '{next_subject}'? (s/n): ").lower()
if done == "s":
    # Incrementa contador de vezes completadas
    data["times_completed"] += 1

    # Registrar estudo
    data["history"].append({
        "cycle_index": next_index,
        "subject": next_subject,
        "type": "Estudo"
    })
    
    # Agendar revisão imediata no mesmo dia se for a primeira vez
    if first_time:
        data["history"].append({
            "cycle_index": next_index,
            "subject": next_subject,
            "type": "Revisão Hoje"
        })

    # Atualizar futuras revisões
    for offset in REVIEW_OFFSETS:
        review_index = (next_index + offset) % len(CYCLE)
        data["future_reviews"].append({
            "due_index": review_index,
            "subject": next_subject,
            "type": f"D+{offset}"
        })
    
    # Remover revisões que acabaram de ser feitas
    data["future_reviews"] = [r for r in data["future_reviews"] if r["due_index"] != next_index]
    
    print(f"✅ Bloco registrado e revisões futuras agendadas. Você completou {data['times_completed']} blocos até agora.")

# Salvar JSON
with open("study_data.json", "w") as f:
    json.dump(data, f, indent=4)

# Debug: mostrar tabela
print("\n📊 Tabela de estudos e revisões futuras:")
print("Posição | Assunto                        | Tipo")
print("-"*55)
for i, entry in enumerate(data["history"] + data["future_reviews"], 1):
    print(f"{i:<8} | {entry['subject']:<30} | {entry['type']}")
print("-"*55)

