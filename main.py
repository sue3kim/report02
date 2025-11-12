import copy

# 집합 A 정의
SET_A = [1, 2, 3, 4, 5]
SIZE = 5


def print_matrix(matrix, title="Matrix"):
    """행렬을 보기 좋게 출력하는 함수 (추가 구현 기능)"""
    print(f"\n[{title}]")
    for row in matrix:
        print("  " + " ".join(map(str, row)))
    print()


def input_relation():
    """사용자로부터 5x5 관계 행렬을 입력받는 함수"""
    print("집합 A = {1, 2, 3, 4, 5}에 대한 5x5 관계 행렬을 입력하세요 (0 또는 1, 공백 구분):")
    matrix = []
    for i in range(SIZE):
        while True:
            try:
                row = list(map(int, input(f"{i + 1}행 입력: ").split()))
                if len(row) != SIZE:
                    print(f"오류: {SIZE}개의 숫자를 입력해야 합니다.")
                    continue
                matrix.append(row)
                break
            except ValueError:
                print("오류: 숫자만 입력해주세요.")
    return matrix


def is_reflexive(matrix):
    """반사 관계 판별 (대각 원소가 모두 1인지 확인)"""
    for i in range(SIZE):
        if matrix[i][i] == 0:
            return False
    return True


def is_symmetric(matrix):
    """대칭 관계 판별 (M[i][j] == M[j][i])"""
    for i in range(SIZE):
        for j in range(i + 1, SIZE):
            if matrix[i][j] != matrix[j][i]:
                return False
    return True


def is_transitive(matrix):
    """추이 관계 판별 (M[i][j]=1이고 M[j][k]=1이면 M[i][k]=1)"""
    for i in range(SIZE):
        for j in range(SIZE):
            for k in range(SIZE):
                if matrix[i][j] == 1 and matrix[j][k] == 1 and matrix[i][k] == 0:
                    return False
    return True


def get_equivalence_classes(matrix):
    """동치류를 구하고 출력하는 함수"""
    # 중복 출력을 방지하기 위해 처리된 원소 체크
    visited = [False] * SIZE
    classes = []

    print("\n>>> 동치류(Equivalence Classes) 출력:")
    for i in range(SIZE):
        eq_class = []
        # i와 관계가 있는 모든 j를 찾음 (동치 관계이므로 M[i][j]==1 이면 같은 클래스)
        for j in range(SIZE):
            if matrix[i][j] == 1:
                eq_class.append(SET_A[j])

        # 동치류 출력 (각 원소별로 출력하라는 요구사항 반영)
        print(f"원소 {SET_A[i]}의 동치류: {set(eq_class)}")


def reflexive_closure(matrix):
    """반사 폐포 생성"""
    new_matrix = copy.deepcopy(matrix)
    for i in range(SIZE):
        new_matrix[i][i] = 1
    return new_matrix


def symmetric_closure(matrix):
    """대칭 폐포 생성"""
    new_matrix = copy.deepcopy(matrix)
    for i in range(SIZE):
        for j in range(SIZE):
            if new_matrix[i][j] == 1:
                new_matrix[j][i] = 1
    return new_matrix


def transitive_closure(matrix):
    """추이 폐포 생성 (워셜 알고리즘 사용)"""
    new_matrix = copy.deepcopy(matrix)
    for k in range(SIZE):
        for i in range(SIZE):
            for j in range(SIZE):
                # M[i][j]가 1이거나, (M[i][k]와 M[k][j]가 둘 다 1)이면 1
                if new_matrix[i][j] == 1 or (new_matrix[i][k] == 1 and new_matrix[k][j] == 1):
                    new_matrix[i][j] = 1
    return new_matrix


def main():
    # 1. 관계 행렬 입력
    relation = input_relation()

    # 2. 관계 성질 판별
    ref = is_reflexive(relation)
    sym = is_symmetric(relation)
    tra = is_transitive(relation)

    print("\n" + "=" * 30)
    print(f"반사 관계: {ref}")
    print(f"대칭 관계: {sym}")
    print(f"추이 관계: {tra}")
    print("=" * 30)

    is_equivalence = ref and sym and tra

    if is_equivalence:
        print("\n[결과] 입력된 관계는 '동치 관계'입니다.")
        # 3. 동치류 출력
        get_equivalence_classes(relation)
    else:
        print("\n[결과] 입력된 관계는 '동치 관계'가 아닙니다.")
        print(">>> 동치 관계를 만들기 위해 폐포(Closure)를 생성합니다.\n")

        current_matrix = copy.deepcopy(relation)

        # 4. 폐포 구현 기능 (순차적 적용: 반사 -> 대칭 -> 추이)

        # 반사 폐포
        if not ref:
            print("--- 반사 폐포 적용 ---")
            print_matrix(current_matrix, "변환 전")
            current_matrix = reflexive_closure(current_matrix)
            print_matrix(current_matrix, "변환 후 (반사성 만족)")

        # 대칭 폐포 (반사 폐포가 적용된 행렬에 대해 수행)
        # 주의: 이미 대칭이더라도 반사 폐포 과정에서 대칭이 깨질 수 있거나,
        # 동치 관계 형성을 위해 논리적으로 확인이 필요함.
        if not is_symmetric(current_matrix):
            print("--- 대칭 폐포 적용 ---")
            print_matrix(current_matrix, "변환 전")
            current_matrix = symmetric_closure(current_matrix)
            print_matrix(current_matrix, "변환 후 (대칭성 만족)")

        # 추이 폐포 (반사, 대칭이 적용된 행렬에 대해 수행)
        if not is_transitive(current_matrix):
            print("--- 추이 폐포 적용 ---")
            print_matrix(current_matrix, "변환 전")
            current_matrix = transitive_closure(current_matrix)
            print_matrix(current_matrix, "변환 후 (추이성 만족)")

        print("\n>>> 폐포 변환 완료. 최종 관계 행렬로 동치류를 출력합니다.")
        get_equivalence_classes(current_matrix)


if __name__ == "__main__":
    main()