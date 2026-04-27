import { StyleSheet, Text } from "react-native";
import { useAppContext } from "../../context/AppContext";
import content from "../../assets/featured-content/content.json";

export default function FocusedContentTagline() {
  const { focusedContent } = useAppContext();

  const item = content.find((c) => c.title === focusedContent);
  if (!item) return null;

  return <Text style={styles.tagline}>{item.tagline}</Text>;
}

const styles = StyleSheet.create({
  tagline: {
    color: "#ccc",
    fontSize: 16,
    fontWeight: "400",
  },
});
