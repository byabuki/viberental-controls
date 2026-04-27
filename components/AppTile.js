import { Image, StyleSheet, Text, View } from "react-native";
import appIcons from "../assets/streaming-apps/appIcons";

export default function AppTile({ app }) {
  return (
    <View style={styles.container}>
      <Image source={appIcons[app.id]} style={styles.icon} />
      <Text style={styles.title}>{app.title}</Text>
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    alignItems: "center",
    gap: 12,
  },
  icon: {
    width: 120,
    height: 120,
    borderRadius: 24,
  },
  title: {
    fontSize: 16,
    fontWeight: "600",
    color: "#fff",
  },
});
