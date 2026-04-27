import { StyleSheet, Text } from "react-native";
import { useAppContext } from "../../context/AppContext";
import content from "../../assets/featured-content/content.json";

export default function FocusedContentTitle() {
  const { focusedContent } = useAppContext();

  const item = content.find((c) => c.title === focusedContent);
  if (!item) return null;

  return <Text style={styles.title}>{item.title}</Text>;
}

const styles = StyleSheet.create({
  title: {
    color: "#fff",
    fontSize: 32,
    fontWeight: "700",
  },
});
