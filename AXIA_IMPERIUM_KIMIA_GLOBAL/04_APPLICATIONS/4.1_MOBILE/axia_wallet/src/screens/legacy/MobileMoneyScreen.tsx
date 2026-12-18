
/**
 * MobileMoneyScreen — 6 Providers Mobile Money
 * Author : LESSIKA DELUI-LOGICK
 */
import React, { useEffect, useState } from 'react';
import { View, Text, StyleSheet, TouchableOpacity, TextInput, FlatList, Modal, ActivityIndicator } from 'react-native';
import { Colors, Spacing, Radius } from '@theme/tokens';
import API from '@services/api';

export default function MobileMoneyScreen() {
  const [providers, setProviders] = useState<any[]>([]);
  const [selected, setSelected] = useState<any>(null);
  const [mode, setMode] = useState<'deposit'|'withdraw'>('deposit');
  const [amount, setAmount] = useState('');
  const [phone, setPhone] = useState('');
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState<string>('');

  useEffect(() => { API.getMMProviders().then(r => setProviders(r.data)); }, []);

  const submit = async () => {
    if (!selected || !amount || !phone) return;
    setLoading(true);
    try {
      const fn = mode === 'deposit' ? API.mmDeposit : API.mmWithdraw;
      const r  = await fn(selected.id, phone, parseFloat(amount));
      setResult(r.data?.message || r.data?.reference || 'Traitement en cours...');
    } catch { setResult('Erreur de traitement'); }
    setLoading(false);
  };

  return (
    <View style={styles.c}>
      <Text style={styles.title}>MOBILE MONEY — 6 PROVIDERS</Text>
      <View style={styles.tabs}>
        {(['deposit','withdraw'] as const).map(m => (
          <TouchableOpacity key={m} style={[styles.tab, mode===m && styles.tabActive]}
            onPress={() => setMode(m)}>
            <Text style={[styles.tabTxt, mode===m && styles.tabTxtA]}>
              {m==='deposit' ? '📥 Dépôt' : '📤 Retrait'}
            </Text>
          </TouchableOpacity>
        ))}
      </View>
      <Text style={styles.label}>Choisir un provider :</Text>
      <FlatList horizontal data={providers} keyExtractor={p=>p.id}
        showsHorizontalScrollIndicator={false}
        contentContainerStyle={{ gap:10, paddingBottom:10 }}
        renderItem={({ item: p }) => (
          <TouchableOpacity style={[styles.prov, selected?.id===p.id && styles.provSel,
            { borderColor: p.color+'88' }]} onPress={() => setSelected(p)}>
            <View style={[styles.provDot, { backgroundColor: p.color }]} />
            <Text style={styles.provName}>{p.name}</Text>
          </TouchableOpacity>
        )} />
      {selected && (
        <View style={styles.form}>
          <Text style={styles.label}>Numéro Mobile Money :</Text>
          <TextInput style={styles.inp} placeholder="+225 00 00 00 00" placeholderTextColor="rgba(255,255,255,0.3)"
            value={phone} onChangeText={setPhone} keyboardType="phone-pad" />
          <Text style={styles.label}>Montant (FCFA) :</Text>
          <TextInput style={styles.inp} placeholder="ex: 50000" placeholderTextColor="rgba(255,255,255,0.3)"
            value={amount} onChangeText={setAmount} keyboardType="numeric" />
          <TouchableOpacity style={styles.btn} onPress={submit} disabled={loading}>
            {loading ? <ActivityIndicator color={Colors.bg.primary} /> :
              <Text style={styles.btnTxt}>{mode==='deposit' ? 'DÉPOSER' : 'RETIRER'}</Text>}
          </TouchableOpacity>
          {result ? <Text style={styles.result}>{result}</Text> : null}
        </View>
      )}
    </View>
  );
}

const styles = StyleSheet.create({
  c:        { flex:1, backgroundColor: Colors.bg.primary, padding: Spacing.md },
  title:    { fontFamily:'Orbitron-Bold', fontSize:10, letterSpacing:3, color:'rgba(244,192,53,0.5)', marginBottom:14 },
  tabs:     { flexDirection:'row', gap:8, marginBottom:14 },
  tab:      { flex:1, padding: Spacing.sm, borderRadius: Radius.md, backgroundColor: Colors.bg.card, alignItems:'center', borderWidth:1, borderColor: Colors.border.subtle },
  tabActive:{ backgroundColor:'rgba(244,192,53,0.12)', borderColor: Colors.gold.secondary },
  tabTxt:   { fontSize:12, fontWeight:'600', color: Colors.text.secondary },
  tabTxtA:  { color: Colors.gold.primary },
  label:    { fontSize:11, color: Colors.text.secondary, marginBottom:6, fontWeight:'600' },
  prov:     { alignItems:'center', gap:4, backgroundColor: Colors.bg.card, borderRadius: Radius.md, padding: Spacing.sm, borderWidth:1.5, minWidth:90 },
  provSel:  { backgroundColor:'rgba(244,192,53,0.08)' },
  provDot:  { width:24, height:24, borderRadius:12 },
  provName: { fontSize:10, color: Colors.text.secondary, textAlign:'center' },
  form:     { marginTop:14 },
  inp:      { backgroundColor: Colors.bg.card, borderRadius: Radius.md, padding: Spacing.sm, color: Colors.text.primary, borderWidth:1, borderColor: Colors.border.subtle, marginBottom:10 },
  btn:      { backgroundColor: Colors.gold.primary, borderRadius: Radius.md, padding: Spacing.md, alignItems:'center', marginTop:6 },
  btnTxt:   { fontFamily:'Orbitron-Bold', fontSize:12, fontWeight:'900', color: Colors.bg.primary, letterSpacing:2 },
  result:   { marginTop:10, padding: Spacing.sm, backgroundColor:'rgba(0,217,126,0.08)', borderRadius: Radius.sm, color: Colors.status.success, textAlign:'center' },
});
