:- ensure_loaded("pokemon_list.pl").
:- ensure_loaded("pokemon_info_attacks.pl").
:- ensure_loaded("pokemon_route.pl").

player_starts(0,0).

next_rooms(X, Y, Rooms) :-
    route(Route),
    findall(
        [Id, Name, Level, NewX, NewY, Types],
        (
            adjacent(X, Y, NewX, NewY),
            inside_route(Route, NewX, NewY),
            room_info(Route, NewX, NewY, Id, Level),
            Id \= 0,
            pokemon(Id, Name, Types)
        ),
        Rooms
    ).

adjacent(X, Y, NewX, Y) :-
    NewX is X - 1.
adjacent(X, Y, NewX, Y) :-
    NewX is X + 1.
adjacent(X, Y, X, NewY) :-
    NewY is Y - 1.
adjacent(X, Y, X, NewY) :-
    NewY is Y + 1.

inside_route(Route, X, Y) :-
    X >= 0,
    Y >= 0,
    get_pos(Route, X, Row),
    get_pos(Row, Y, _).

room_info(Route, X, Y, Id, Level) :-
    get_pos(Route, X, Row),
    get_pos(Row, Y, (Id, Level)).

get_pos([H|_], 0, H).
get_pos([_|T], N, Elem) :-
    N > 0,
    N1 is N - 1,
    get_pos(T, N1, Elem).