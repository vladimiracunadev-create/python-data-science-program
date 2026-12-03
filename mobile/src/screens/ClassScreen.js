import React, { useEffect, useState } from "react";
import {
  Alert,
  Linking,
  SafeAreaView,
  ScrollView,
  StyleSheet,
  Text,
  TouchableOpacity,
  View,
} from "react-native";

import Markdown from "react-native-markdown-display";

import DiagnosticQuiz from "../components/DiagnosticQuiz";
import LessonImage from "../components/LessonImage";
import CodeBlock from "../components/CodeBlock";
import { isClassCompleted, removeProgress, saveProgress } from "../utils/progress";
import { levelColor } from "../theme";

const colors = {
  bg: "#0f0f1a",
  bgCard: "#1a1a2e",
  bgMuted: "#0f172a",
  accent: "#22c55e",
  accentBlue: "#3b82f6",
  text: "#f1f5f9",
  textMuted: "#94a3b8",
  border: "#334155",
};

export default function ClassScreen({ route }) {
  const { classData } = route.params;
  const hasQuiz = Boolean(classData.quiz?.questions?.length);
  const hasColab = Boolean(classData.colabUrl);

  // Listas con default: el curriculo siempre las trae, pero un parametro de ruta
  // incompleto no debe tumbar la pantalla.
  const outcomes = classData.outcomes ?? [];
  const topics = classData.topics ?? [];
  const materials = classData.materials ?? [];
  const exercises = classData.exercises ?? [];
  const codeExamples = classData.codeExamples ?? [];

  const hasLesson = Boolean(classData.lesson);
  const initialTab = hasQuiz ? "quiz" : hasLesson ? "lesson" : "theory";

  const [activeTab, setActiveTab] = useState(initialTab);
  const [completed, setCompleted] = useState(false);

  useEffect(() => {
    setActiveTab(initialTab);
  }, [classData.id, initialTab]);

  useEffect(() => {
    isClassCompleted(classData.id).then(setCompleted);
  }, [classData.id]);

  const handleOpenColab = async () => {
    if (!classData.colabUrl) {
      return;
    }

    const canOpen = await Linking.canOpenURL(classData.colabUrl);
    if (canOpen) {
      await Linking.openURL(classData.colabUrl);
      return;
    }

    Alert.alert(
      "No se pudo abrir Colab",
      "Verifica que tengas conexión a internet y un navegador disponible.",
      [{ text: "OK" }]
    );
  };

  const handleToggleCompleted = async () => {
    if (completed) {
      await removeProgress(classData.id);
      setCompleted(false);
      return;
    }

    await saveProgress(classData.id);
    setCompleted(true);
  };

  const TheoryTab = () => (
    <ScrollView style={styles.tabContent} showsVerticalScrollIndicator={false}>
      <View style={styles.card}>
        <Text style={styles.cardTitle}>Enfoque del módulo</Text>
        <Text style={styles.cardText}>{classData.theory}</Text>
      </View>

      <View style={styles.card}>
        <Text style={styles.cardTitle}>Resultados esperados</Text>
        {outcomes.map((item, index) => (
          <View key={`outcome-${index}`} style={styles.rowItem}>
            <View style={styles.bullet} />
            <Text style={styles.rowText}>{item}</Text>
          </View>
        ))}
      </View>

      <View style={styles.card}>
        <Text style={styles.cardTitle}>Temas de esta clase</Text>
        {topics.map((item, index) => (
          <View key={`topic-${index}`} style={styles.rowItem}>
            <View style={[styles.bullet, styles.bulletBlue]} />
            <Text style={styles.rowText}>{item}</Text>
          </View>
        ))}
      </View>

      <View style={styles.card}>
        <Text style={styles.cardTitle}>Materiales del módulo</Text>
        <View style={styles.materialsWrap}>
          {materials.map((item, index) => (
            <View key={`material-${index}`} style={styles.materialChip}>
              <Text style={styles.materialChipText}>{item}</Text>
            </View>
          ))}
        </View>
      </View>

      <Text style={styles.sectionTitle}>Bloques de codigo documentados</Text>
      {codeExamples.length > 0 ? (
        codeExamples.map((example) => (
          <View key={example.id} style={styles.exampleCard}>
            <Text style={styles.exampleTitle}>{example.title}</Text>
            <Text style={styles.exampleExplanation}>{example.explanation}</Text>
            <View style={styles.schemaBox}>
              <Text style={styles.schemaText}>{example.schema}</Text>
            </View>
            <CodeBlock
              code={example.code}
              language={example.language ?? "python"}
              title={example.title}
            />
          </View>
        ))
      ) : (
        <View style={styles.card}>
          <Text style={styles.cardText}>
            Este módulo pone el foco en lectura, diagnóstico o planificación. Revisa la teoría y el
            diagnóstico para interpretar el contenido.
          </Text>
        </View>
      )}

      <View style={styles.bottomSpacer} />
    </ScrollView>
  );

  const ExercisesTab = () => (
    <ScrollView style={styles.tabContent} showsVerticalScrollIndicator={false}>
      <View style={styles.card}>
        <Text style={styles.cardTitle}>Cómo practicar</Text>
        <Text style={styles.cardText}>
          Resuelve los ejercicios en orden. Abre el notebook de la clase en Colab para ejecutarlos y
          deja comentarios breves sobre qué hace cada paso y para qué sirve.
        </Text>
      </View>

      {/* Ejercicios del currículo — la práctica principal de casi todas las clases */}
      {exercises.map((exercise, index) => (
        <View key={`${classData.id}-ex-${index}`} style={styles.exerciseCard}>
          <Text style={styles.exerciseNumber}>Ejercicio {index + 1}</Text>
          <Text style={styles.exampleExplanation}>{exercise}</Text>
        </View>
      ))}

      {/* Bloques de código, solo en las clases que los traen en el README */}
      {codeExamples.map((example, index) => (
        <View key={example.id} style={styles.exerciseCard}>
          <Text style={styles.exerciseNumber}>Código {index + 1}</Text>
          <Text style={styles.exampleTitle}>{example.title}</Text>
          <Text style={styles.exampleExplanation}>{example.explanation}</Text>
          <View style={styles.schemaBox}>
            <Text style={styles.schemaText}>{example.schema}</Text>
          </View>
          <CodeBlock code={example.code} language={example.language ?? "python"} />
        </View>
      ))}

      {exercises.length === 0 && codeExamples.length === 0 ? (
        <View style={styles.card}>
          <Text style={styles.cardText}>
            Esta clase no lista ejercicios en el material. Abre el notebook en Colab para practicarla.
          </Text>
        </View>
      ) : null}

      <View style={styles.bottomSpacer} />
    </ScrollView>
  );

  const LessonTab = () => (
    <ScrollView style={styles.tabContent} showsVerticalScrollIndicator={false}>
      <Markdown style={lessonStyles} rules={lessonRules}>
        {classData.lesson}
      </Markdown>
      <View style={styles.bottomSpacer} />
    </ScrollView>
  );

  const QuizTab = () => (
    <ScrollView style={styles.tabContent} showsVerticalScrollIndicator={false}>
      <DiagnosticQuiz quiz={classData.quiz} />
    </ScrollView>
  );

  return (
    <SafeAreaView style={styles.safeArea}>
      <View style={styles.headerCard}>
        <View style={styles.headerRow}>
          <View style={styles.numberBadge}>
            <Text style={styles.numberBadgeText}>{classData.number}</Text>
          </View>

          <View style={styles.headerTextBlock}>
            <Text style={styles.title}>{classData.title}</Text>
            <Text style={styles.description}>{classData.description}</Text>
            <View style={styles.badgesRow}>
              <View
                style={[styles.levelBadge, { backgroundColor: levelColor(classData.level) }]}
              >
                <Text style={styles.levelBadgeText}>{classData.level}</Text>
              </View>
              <View style={styles.durationBadge}>
                <Text style={styles.durationText}>{classData.duration}</Text>
              </View>
            </View>
          </View>
        </View>
      </View>

      <View style={styles.tabBar}>
        {hasLesson ? (
          <TouchableOpacity
            style={[styles.tabButton, activeTab === "lesson" && styles.tabButtonActive]}
            onPress={() => setActiveTab("lesson")}
          >
            <Text style={[styles.tabButtonText, activeTab === "lesson" && styles.tabButtonTextActive]}>
              Lección
            </Text>
          </TouchableOpacity>
        ) : null}

        <TouchableOpacity
          style={[styles.tabButton, activeTab === "theory" && styles.tabButtonActive]}
          onPress={() => setActiveTab("theory")}
        >
          <Text style={[styles.tabButtonText, activeTab === "theory" && styles.tabButtonTextActive]}>
            Teoría
          </Text>
        </TouchableOpacity>

        <TouchableOpacity
          style={[styles.tabButton, activeTab === "exercises" && styles.tabButtonActive]}
          onPress={() => setActiveTab("exercises")}
        >
          <Text
            style={[styles.tabButtonText, activeTab === "exercises" && styles.tabButtonTextActive]}
          >
            Práctica
          </Text>
        </TouchableOpacity>

        {hasQuiz ? (
          <TouchableOpacity
            style={[styles.tabButton, activeTab === "quiz" && styles.tabButtonActive]}
            onPress={() => setActiveTab("quiz")}
          >
            <Text style={[styles.tabButtonText, activeTab === "quiz" && styles.tabButtonTextActive]}>
              Diagnóstico
            </Text>
          </TouchableOpacity>
        ) : null}
      </View>

      <View style={styles.contentArea}>
        {activeTab === "lesson" && hasLesson ? <LessonTab /> : null}
        {activeTab === "theory" ? <TheoryTab /> : null}
        {activeTab === "exercises" ? <ExercisesTab /> : null}
        {activeTab === "quiz" && hasQuiz ? <QuizTab /> : null}
      </View>

      <View style={styles.bottomBar}>
        <TouchableOpacity
          style={[styles.completeButton, completed && styles.completeButtonDone]}
          onPress={handleToggleCompleted}
        >
          <Text style={styles.completeButtonText}>
            {completed ? "Completada" : "Marcar completada"}
          </Text>
        </TouchableOpacity>

        {hasColab ? (
          <TouchableOpacity style={styles.colabButton} onPress={handleOpenColab}>
            <Text style={styles.colabButtonText}>Abrir en Colab</Text>
          </TouchableOpacity>
        ) : null}
      </View>
    </SafeAreaView>
  );
}

// Cada diagrama llega como ``lesson://clave`` y se resuelve a un PNG empaquetado.
const lessonRules = {
  image: (node) => (
    <LessonImage key={node.key} source={node.attributes.src} alt={node.attributes.alt} />
  ),
};

const lessonStyles = {
  body: { color: colors.text, fontSize: 15, lineHeight: 23 },
  heading3: { color: colors.accent, fontSize: 17, fontWeight: "700", marginTop: 14 },
  code_inline: { backgroundColor: colors.bgMuted, color: colors.text },
  code_block: { backgroundColor: colors.bgMuted, color: colors.text, borderColor: colors.border },
  fence: { backgroundColor: colors.bgMuted, color: colors.text, borderColor: colors.border },
  blockquote: { backgroundColor: colors.bgCard, borderColor: colors.accent },
  table: { borderColor: colors.border },
  tr: { borderColor: colors.border },
};

const styles = StyleSheet.create({
  safeArea: {
    flex: 1,
    backgroundColor: colors.bg,
  },
  headerCard: {
    backgroundColor: colors.bgCard,
    borderBottomWidth: 1,
    borderBottomColor: colors.border,
    paddingHorizontal: 16,
    paddingVertical: 14,
  },
  headerRow: {
    flexDirection: "row",
    gap: 12,
    alignItems: "flex-start",
  },
  numberBadge: {
    width: 46,
    height: 46,
    borderRadius: 23,
    backgroundColor: colors.accent,
    alignItems: "center",
    justifyContent: "center",
  },
  numberBadgeText: {
    color: "#04110a",
    fontSize: 18,
    fontWeight: "800",
  },
  headerTextBlock: {
    flex: 1,
  },
  title: {
    color: colors.text,
    fontSize: 18,
    fontWeight: "700",
    marginBottom: 4,
  },
  description: {
    color: colors.textMuted,
    fontSize: 13,
    lineHeight: 19,
    marginBottom: 8,
  },
  badgesRow: {
    flexDirection: "row",
    gap: 8,
    flexWrap: "wrap",
  },
  levelBadge: {
    paddingHorizontal: 8,
    paddingVertical: 3,
    borderRadius: 6,
  },
  levelBadgeText: {
    color: "#04110a",
    fontSize: 11,
    fontWeight: "800",
  },
  durationBadge: {
    paddingHorizontal: 8,
    paddingVertical: 3,
    borderRadius: 6,
    backgroundColor: colors.bgMuted,
  },
  durationText: {
    color: colors.textMuted,
    fontSize: 11,
    fontWeight: "600",
  },
  tabBar: {
    flexDirection: "row",
    backgroundColor: colors.bgCard,
    borderBottomWidth: 1,
    borderBottomColor: colors.border,
  },
  tabButton: {
    flex: 1,
    paddingVertical: 12,
    alignItems: "center",
  },
  tabButtonActive: {
    borderBottomWidth: 2,
    borderBottomColor: colors.accent,
  },
  tabButtonText: {
    color: colors.textMuted,
    fontSize: 14,
    fontWeight: "600",
  },
  tabButtonTextActive: {
    color: colors.accent,
  },
  contentArea: {
    flex: 1,
  },
  tabContent: {
    flex: 1,
    paddingHorizontal: 16,
    paddingTop: 16,
  },
  card: {
    backgroundColor: colors.bgCard,
    borderRadius: 12,
    borderWidth: 1,
    borderColor: colors.border,
    padding: 14,
    marginBottom: 16,
  },
  cardTitle: {
    color: colors.text,
    fontSize: 15,
    fontWeight: "700",
    marginBottom: 10,
  },
  cardText: {
    color: colors.textMuted,
    fontSize: 14,
    lineHeight: 22,
  },
  rowItem: {
    flexDirection: "row",
    alignItems: "flex-start",
    gap: 10,
    marginBottom: 8,
  },
  bullet: {
    width: 8,
    height: 8,
    borderRadius: 4,
    backgroundColor: colors.accent,
    marginTop: 6,
  },
  bulletBlue: {
    backgroundColor: colors.accentBlue,
  },
  rowText: {
    flex: 1,
    color: colors.textMuted,
    lineHeight: 21,
  },
  materialsWrap: {
    flexDirection: "row",
    flexWrap: "wrap",
    gap: 8,
  },
  materialChip: {
    backgroundColor: colors.bgMuted,
    borderRadius: 999,
    borderWidth: 1,
    borderColor: colors.border,
    paddingHorizontal: 10,
    paddingVertical: 6,
  },
  materialChipText: {
    color: colors.text,
    fontSize: 12,
  },
  sectionTitle: {
    color: colors.text,
    fontSize: 16,
    fontWeight: "700",
    marginBottom: 12,
  },
  exampleCard: {
    marginBottom: 20,
  },
  exampleTitle: {
    color: colors.text,
    fontSize: 15,
    fontWeight: "700",
    marginBottom: 6,
  },
  exampleExplanation: {
    color: colors.textMuted,
    fontSize: 13,
    lineHeight: 20,
    marginBottom: 8,
  },
  schemaBox: {
    backgroundColor: colors.bgMuted,
    borderRadius: 8,
    borderLeftWidth: 3,
    borderLeftColor: colors.accentBlue,
    padding: 12,
    marginBottom: 10,
  },
  schemaText: {
    color: "#93c5fd",
    fontFamily: "monospace",
    fontSize: 11,
    lineHeight: 17,
  },
  exerciseCard: {
    marginBottom: 24,
  },
  exerciseNumber: {
    color: colors.accentBlue,
    fontSize: 11,
    fontWeight: "700",
    marginBottom: 4,
    textTransform: "uppercase",
  },
  bottomBar: {
    flexDirection: "row",
    gap: 10,
    padding: 12,
    backgroundColor: colors.bgCard,
    borderTopWidth: 1,
    borderTopColor: colors.border,
  },
  completeButton: {
    flex: 1,
    borderRadius: 10,
    borderWidth: 1,
    borderColor: colors.border,
    backgroundColor: colors.bgMuted,
    paddingVertical: 13,
    alignItems: "center",
  },
  completeButtonDone: {
    backgroundColor: "#0b1d12",
    borderColor: colors.accent,
  },
  completeButtonText: {
    color: colors.text,
    fontWeight: "700",
  },
  colabButton: {
    flex: 1,
    borderRadius: 10,
    backgroundColor: colors.accent,
    paddingVertical: 13,
    alignItems: "center",
  },
  colabButtonText: {
    color: "#04110a",
    fontWeight: "800",
  },
  bottomSpacer: {
    height: 96,
  },
});
