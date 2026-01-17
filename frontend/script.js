function addToDO() {
    todoList.innerHTML += '<li><input type ="checkbox">' + todoTask.value + '</li>';
    todoTask.value = '';
}
