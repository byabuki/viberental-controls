import { StyleSheet, Text } from "react-native";
import { useAppContext } from "../../context/AppContext";
import content from "../../assets/featured-content/content.json";

export default function FocusedContentDescription() {
  const { focusedContent } = useAppContext();

  const item = content.find((c) => c.title === focusedContent);
  if (!item) return null;

  return <Text style={styles.description}>{item.description}</Text>;
}

const styles = StyleSheet.create({
  description: {
    color: "#aaa",
    fontSize: 16,
    fontWeight: "400",
    lineHeight: 20,
    padding: 16,
  },
});
