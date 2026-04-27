import { ScrollView, StyleSheet, Text, View } from "react-native";
import AppTile from "./AppTile";

export default function AppTileRow({ apps = [] }) {
  return (
    <View style={styles.container}>
      <Text style={styles.title}>Your Apps</Text>
      <ScrollView
        horizontal
        showsHorizontalScrollIndicator={false}
        contentContainerStyle={styles.row}
      >
        {apps.map((app) => (
          <AppTile key={app.id} app={app} />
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
