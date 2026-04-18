export async function getHRSnapshot() {
  // محاكاة استدعاء API
  return {
    employees: [
      { id: "1", employee_code: "EMP-001", full_name: "أحمد محمد علي", department: "الإنتاج", hire_date: "2024-01-01", is_active: true },
      { id: "2", employee_code: "EMP-002", full_name: "سارة محمود", department: "المبيعات", hire_date: "2024-02-15", is_active: true },
    ],
    payments: [
      { id: "101", employee_id: "1", amount: 5000, payment_type: "SALARY", payment_date: "2024-04-01" },
    ]
  };
}
