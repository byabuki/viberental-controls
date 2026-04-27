import { ScrollView, StyleSheet, Text, View } from "react-native";
import ContentTile from "./ContentTile";
import content from "../assets/featured-content/content.json";

export default function ContentTileRow() {
  return (
    <View style={styles.container}>
      <Text style={styles.title}>Featured Content</Text>
      <ScrollView
        horizontal
        showsHorizontalScrollIndicator={false}
        contentContainerStyle={styles.row}
      >
        {content.map((item) => (
          <ContentTile key={item.title} content={item} />
        ))}
      </ScrollView>
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    width: "100%",
    backgroundColor: "rgba(46, 46, 46, 0.3)",
  },
  title: {
    color: "#fff",
    fontSize: 16,
    fontWeight: "600",
    paddingHorizontal: 16,
    paddingTop: 16,
    paddingBottom: 8,
  },
  row: {
    flexDirection: "row",
    gap: 16,
    paddingHorizontal: 16,
    paddingBottom: 24,
  },
});
