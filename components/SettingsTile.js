import { StyleSheet, Text, View } from "react-native";

export default function SettingsTile() {
  return (
    <View style={styles.container}>
      <View style={styles.icon}>
        <Text style={styles.iconText}>⚙️</Text>
      </View>
      <Text style={styles.title}>Settings</Text>
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    alignItems: "center",
    gap: 12,
  },
  icon: {
    width: 80,
    height: 80,
    borderRadius: 24,
    backgroundColor: "#3a3a3a",
    alignItems: "center",
    justifyContent: "center",
  },
  iconText: {
    fontSize: 48,
  },
  title: {
    fontSize: 16,
    fontWeight: "600",
    color: "#fff",
  },
});
