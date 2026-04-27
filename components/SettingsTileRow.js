import { StyleSheet, View } from "react-native";
import SettingsTile from "./SettingsTile";

export default function SettingsTileRow() {
  return (
    <View style={styles.row}>
      <SettingsTile />
    </View>
  );
}

const styles = StyleSheet.create({
  row: {
    flexDirection: "row",
    justifyContent: "flex-end",
    width: "100%",
    paddingHorizontal: 16,
    paddingVertical: 24,
    backgroundColor: "#2e2e2e",
  },
});
