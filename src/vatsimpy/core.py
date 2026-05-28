from request import sendVRequest
from datetime import datetime

def getTypeHours(member_id:int, type:int) -> int:
    '''Gets a users amount of hours as a pilot, controller, or both.

    Args:
        member_id (int): Users VATSIM CID
        type (int): Type of connection (0: Pilot, 1: ATC, 2: Both)

    Returns:
        int: Total amount of hours in the parsed type
    '''
    stats = sendVRequest(f'https://api.vatsim.net/v2/members/{member_id}/stats')
    if type == 0:
        pilotHours = stats.json()['pilot']
        return pilotHours
    elif type == 1:
        atcHours = stats.json()['atc']
        return atcHours
    elif type == 2:
        totalHours = stats.json()['pilot'] + stats.json()['atc']
        return totalHours

def getRatingHours(member_id:int, rating:int) -> int:
    '''Gets a users amount of controller hours as a certain rating.

    Args:
        member_id (int): Users VATSIM CID
        rating (int): Controller rating (0: S1, 1: S2, 2: S3, 3: C1, 4: C2, 5: C3, 6: I1, 7: I2, 8: I3, 9: SUP, 10: ADM)

    Returns:
        int: Total amount of hours as the parsed rating
    '''
    stats = sendVRequest(f'https://api.vatsim.net/v2/members/{member_id}/stats')
    ratingHours = stats.json()[rating+3]
    return ratingHours

def getATCCallsignHours(member_id:int, callsign:str) -> int:
    '''Gets a users amount of controller hours with a substring in the connection callsign.

    Args:
        member_id (int): Users VATSIM CID
        callsign (str): Callsign substring 

    Returns:
        int: Total amount of hours with the substring in the connection callsign
    '''
    atcConns = sendVRequest(f'https://api.vatsim.net/v2/members{member_id}/atc')
    connsJson = atcConns.json()
    totalHours = 0
    for conn in connsJson:
        if callsign in conn['connection_id']['callsign']:
            startT = conn['connection_id']['start']
            endT = conn['connection_id']['end']
            dt1 = datetime.fromisoformat(startT.replace('Z', '+00:00'))
            dt2 = datetime.fromisoformat(endT.replace('Z', '+00:00'))
            delta = dt2-dt1
            hours = delta.total_seconds / 3600
            totalHours+=hours
    return totalHours

def getPilotCallsignHours(member_id:int, callsign:str) -> int:
    '''Gets a users amount of pilot hours with a substring in the connection callsign.

    Args:
        member_id (int): Users VATSIM CID
        callsign (str): Callsign substring 

    Returns:
        int: Total amount of hours with the substring in the connection callsign
    '''
    pilotConns = sendVRequest(f'https://api.vatsim.net/v2/members{member_id}/history')
    connsJson = pilotConns.json()
    totalHours = 0
    for conn in connsJson:
        if callsign in conn['connection_id']['callsign']:
            startT = conn['connection_id']['start']
            endT = conn['connection_id']['end']
            dt1 = datetime.fromisoformat(startT.replace('Z', '+00:00'))
            dt2 = datetime.fromisoformat(endT.replace('Z', '+00:00'))
            delta = dt2-dt1
            hours = delta.total_seconds / 3600
            totalHours+=hours
    return totalHours

def getOnlinePilots():
    '''Returns all pilots connected to the network.

    Args:
        None

    Returns
        Any: JSON of all connected pilots (see https://vatsim.dev/api/core-api/members-api-online)
    '''
    pilotCount = sendVRequest('https://api.vatsim.net/v2/members/online')
    return pilotCount.json()

def getOnlineATC():
    '''Returns all pilots connected to the network.

    Args:
        None

    Returns
        Any: JSON of all connected ATC (see https://vatsim.dev/api/core-api/atc-api-online-atc)
    '''
    atcCount = sendVRequest('https://api.vatsim.net/v2/atc/online')
    return atcCount.json()

def getOnlineConns(type:int) -> int:
    '''Gets the amount of connections as pilots, atc, or both.

    Args:
        type (int): Type of connection (0: Pilot, 1: ATC, 2: Both)

    Returns:
        int: Amount of connections
    '''
    if type == 0:
        return len(getOnlinePilots())
    elif type == 1:
        return len(getOnlineATC())
    elif type == 2:
        return len(getOnlinePilots()) + len(getOnlineATC())

def getHistoricalATC():
    '''Gets all historical ATC connections

    Args:
        None

    Returns
        Any: JSON of all historical ATC (see https://vatsim.dev/api/core-api/atc-api-history-atc)
    '''
    historicalATC = sendVRequest('https://api.vatsim.net/v2/atc/history')
    return historicalATC.json()

def getUserPlans(member_id:int):
    '''Gets the last 50 flight plans filed by a user.
    
    Args:
        member_id (int): Users VATSIM CID

    returns:
        Any: JSON of users last 50 flight plans (see https://vatsim.dev/api/core-api/members-api-retrieve-member-flightplans)
    '''
    plans = sendVRequest(f'https://api.vatsim.net/v2/members/{member_id}/flightplans')
    return plans.json()

def getUserStatus(member_id:int):
    '''Gets a users current connection status. 404 if user is offline.
    
    Args:
        member_id (int): Users VATSIM CID

    Returns:
        Any: JSON of connection status (see https://vatsim.dev/api/core-api/members-api-retrieve-member-status)
    '''
    status = sendVRequest(f'https://api.vatsim.net/v2/members/{member_id}/status')
    return status.json()

def getUserDetails(member_id:int, authKey:str):
    '''Gets a users details.
    
    Args:
        member_id (int): Users VATSIM CID
        authKey (str): VATSIM APIv2 authentication key
    
    Returns:
        Any: JSON of users details (see https://vatsim.dev/api/core-api/members-api-retrieve-member-details)
    '''
    headers = {
        'Accept': 'application/json',
        'X-API-Key': authKey
    }
    details = sendVRequest(f'https://api.vatsim.net/v2/members/{member_id}', headers=headers)
    return details.json()

def updateUserDetails(member_id:int, authKey:str, body:dict):
    '''Updates a users details.
    
    Args:
        member_id (int): Users VATSIM CID
        authKey (str): VATSIM APIv2 authentication key
        body (dict): Dictionary of information to update (see http://vatsim.dev/api/core-api/members-api-update-member-details)
    
    Returns:
        None
    '''
    pass

def getLinkedVatsim(discord_id:int) -> int:
    '''Gets a users linked vatsim ID from their discord ID.
    
    Args:
        discord_id (int): Users Discord ID
    
    Returns:
        int: Users VATSIM CID
    '''
    linked = sendVRequest(f'https://api.vatsim.net/v2/members/discord/{discord_id}')
    return linked.json()['user_id']

def getSubdivisionMembers(subdivision_id:int, authKey:str):
    '''Gets a list of all active members of a subdivision.

    Args:
        subdivision_id (int): Subdivision ID
        authKey (str): VATSIM APIv2 authentication key

    Returns:
        Any: JSON of all subdivision members (see https://vatsim.dev/api/core-api/orgs-api-subdivision-roster)
    '''
    payload = {
        'Access': 'application/json',
        'X-API-Key': authKey
    }
    members = sendVRequest(f'https://api.vatsim.net/v2/orgs/subdivision/{subdivision_id}', payload=payload)
    return members.json()

def getDivisionMembers(division_id:int, authKey:str):
    '''Gets a list of all active members of a division.
    
    Args:
        division_id (int): Division ID
        authKey (str): VATSIM APIv2 authentication key
    
    Returns:
        Any: JSON of all division members (see https://vatsim.dev/api/core-api/orgs-api-division-roster)
    '''
    payload = {
        'Access': 'application/json',
        'X-API-Key': authKey
    }
    members = sendVRequest(f'https://api.vatsim.net/v2/orgs/division/{division_id}', payload=payload)
    return members.json()

if __name__ == "__main__":
    print(getOnlineConns(0))