from expense_tracker import ExpenseTracker
import sys
import argparse

parser = argparse.ArgumentParser(
    prog='e-tracker',
    description="Gerenciador de despesas"
)

subparsers = parser.add_subparsers(dest='command', required=True)

# Adicionar Despesa
d_add = subparsers.add_parser('add', help='Adicionar Despesa')
d_add.add_argument('--description', required=True, help='Descrição da despesa', dest='description')
d_add.add_argument('--amount', type=float, required=True, help='Valor da despesa', dest='amount')

# Listar despesas
d_list = subparsers.add_parser('list', help='Listar todas as despesas')

# Sumário de despesas
d_summary = subparsers.add_parser('summary', help='Sumário de despesas baseado no mes')
d_summary.add_argument('--month', type=int, dest='month', choices=range(1, 13))

# Deletar despesa
d_delete = subparsers.add_parser('delete', help='Deletar despesa')
d_delete.add_argument('--id', required=True, type=int, dest='id')

# Atualizar despesa
d_update = subparsers.add_parser('update', help='Atualizar despesa')
d_update.add_argument('--id', required=True, type=int, dest='id')
d_update.add_argument('--description', dest='description')
d_update.add_argument('--amount', type=float, dest='amount')

def main():
    args = parser.parse_args()

    user_expenses = ExpenseTracker()

    if args.command == "add":
        print(f"Adicionando '{args.description}' com montante {args.amount}")
    elif args.command == "list":
        print(f"Listando tudo")
    elif args.command == "summary":
        print(f"Mostrando sumário para o mes {args.month}")
    elif args.command == "delete":
        print('Deletando despesa ', args.id)
    elif args.command == "update":
        if args.description is None and args.amount is None:
            d_update.error("Informe pelo menos --description ou --amount")
        print(f"Editando {args.id}: description={args.description}, amount={args.amount}")

    try:
        pass
    except OSError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    sys.exit(main())