
/**
 * WalletScreen — Portefeuille KIMIA AXIA
 * Author : LESSIKA DELUI-LOGICK
 */
import React, { useEffect, useState } from 'react';
import { View, Text, StyleSheet, ScrollView, TouchableOpacity, ActivityIndicator } from 'react-native';
import { Colors, Spacing, Radius } from '@theme/tokens';
import API from '@services/api';

export default function WalletScreen({ navigation }: any) {
  const [data, setData] = useState<any>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    API.getTotalBalance().then(r => { setData(r.data); setLoading(false); }).catch(() => setLoading(false));
  }, []);

  if (loading) return (
    <View style={[styles.c, { justifyContent:'center', alignItems:'center' }]}>
      <ActivityIndicator size="large" color={Colors.gold.primary} />
    </View>
  );

  const wallets = [
    { id:'cash',   icon:'💵', label:'AXIA Cash',      amount: data?.wallets?.axia_cash || 0,    color:'#00D97E' },
    { id:'crypto', icon:'₿',  label:'Crypto',          amount: data?.wallets?.crypto_portfolio||0,color:'#F7931A' },
    { id:'invest', icon:'📈', label:'Investissements', amount: data?.wallets?.investments || 0,  color:'#0EA5E9' },
    { id:'defi',   icon:'⚡', label:'DeFi Staké',      amount: data?.wallets?.defi_staked || 0,  color:'#8B5CF6' },
  ];

  return (
    <ScrollView style={styles.c}>
      <Text style={styles.title}>Mes Wallets</Text>
      <View style={styles.totalCard}>
        <Text style={styles.totalLabel}>TOTAL</Text>
        <Text style={styles.totalAmt}>{(data?.total_fcfa || 0).toLocaleString('fr-FR')} ₣</Text>
      </View>
      {wallets.map(w => (
        <TouchableOpacity key={w.id} style={styles.card}
          onPress={() => navigation.navigate('Trading')}>
          <Text style={styles.wIcon}>{w.icon}</Text>
          <View style={{ flex:1 }}>
            <Text style={styles.wLabel}>{w.label}</Text>
            <Text style={[styles.wAmt, { color: w.color }]}>
              {w.amount.toLocaleString('fr-FR')} FCFA
            </Text>
          </View>
          <Text style={{ color: Colors.gold.primary, fontSize:18 }}>›</Text>
        </TouchableOpacity>
      ))}
    </ScrollView>
  );
}

const styles = StyleSheet.create({
  c:         { flex:1, backgroundColor: Colors.bg.primary, padding: Spacing.md },
  title:     { fontFamily:'Orbitron-Bold', fontSize:12, letterSpacing:3, color:'rgba(244,192,53,0.5)', marginBottom:16 },
  totalCard: { backgroundColor: Colors.bg.card, borderRadius: Radius.xl, padding: Spacing.xl, alignItems:'center', marginBottom:16, borderWidth:1, borderColor: Colors.border.active },
  totalLabel:{ fontFamily:'Orbitron-Bold', fontSize:10, letterSpacing:3, color:'rgba(244,192,53,0.5)', marginBottom:8 },
  totalAmt:  { fontFamily:'Orbitron-Bold', fontSize:24, fontWeight:'900', color: Colors.gold.primary },
  card:      { flexDirection:'row', alignItems:'center', backgroundColor: Colors.bg.card, borderRadius: Radius.md, padding: Spacing.md, marginBottom:10, borderWidth:1, borderColor: Colors.border.subtle, gap:12 },
  wIcon:     { fontSize:28 },
  wLabel:    { fontSize:13, fontWeight:'700', color: Colors.text.primary },
  wAmt:      { fontFamily:'ShareTechMono-Regular', fontSize:12, marginTop:2 },
});
