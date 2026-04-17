import { fetchApi } from "@/shared/lib/api";
import { ProductRow, CustomerRow, SupplierRow, WarehouseRow } from "@/shared/types/api";

export async function getMasterDataSnapshot() {
  const [
    products,
    customers,
    suppliers,
    warehouses,
  ] = await Promise.all([
    fetchApi<ProductRow[]>("/products/", []),
    fetchApi<CustomerRow[]>("/customers/", []),
    fetchApi<SupplierRow[]>("/suppliers/", []),
    fetchApi<WarehouseRow[]>("/warehouses/", []),
  ]);

  return {
    products,
    customers,
    suppliers,
    warehouses,
  };
}
