from kivy.app import App
from kivy.uix.widget import Widget
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.anchorlayout import AnchorLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.stacklayout import StackLayout
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.relativelayout import RelativeLayout

from kivy.metrics import dp,sp
from kivy.uix.scrollview import ScrollView
from kivy.uix.pagelayout import PageLayout
from kivy.properties import StringProperty, BooleanProperty, ListProperty
import discoveryGen
import playerInventory
import playerStats
import logging
from kivy.uix.behaviors import ButtonBehavior
from kivy.uix.image import Image
from kivy.graphics import *
from kivy.uix.tabbedpanel import TabbedPanel
from kivy.uix.screenmanager import Screen
from kivy.clock import Clock
from kivy.core.window import Window
from kivy.logger import Logger
from kivy.uix.label import Label
logger = logging.getLogger(__name__)
Window.show_cursor = False 


class MenuScreen(Screen):
    # def init(self, **kwargs): 
    #     super(MenuScreen, self).init(**kwargs)
    #     Window.show_cursor = False 
    #     Clock.schedule_interval(self.cursorPosition, 1 / 60) #FPS

    def __init__(self, **kwargs):
        super(MenuScreen, self).__init__(**kwargs)
        Clock.schedule_interval(self.cursorPosition, 1/60)
    def cursorPosition(self, dt): 
        self.ids.cursor.pos = Window.mouse_pos[0] - self.ids.cursor.width/4.25, \
                              Window.mouse_pos[1] - self.ids.cursor.height/1.1

    def on_touch_down(self,touch):
        self.ids.cursor.source="images/cursor_blade1000x1.png"
        # push the current coordinate, to be able to restore it later
        touch.push()

        # transform the touch coordinate to local space
        touch.apply_transform_2d(self.to_local)

        # dispatch the touch as usual to children
        # the coordinate in the touch is now in local space
        ret = super().on_touch_down(touch)

        # whatever the result, don't forget to pop your transformation
        # after the call, so the coordinate will be back in parent space
        touch.pop()

        # return the result (depending what you want.)
        return ret

    def on_touch_up(self,touch):
        self.ids.cursor.source="images/cursor_blade1000x2.png"


class MyLayout(Widget):
    pass


class TabbedLayoutOg(BoxLayout):

    def stats_pressed(self):
        # self.ids.stats_image.source="images/stats_pressed.png"
        pass

    def stats_released(self):
        # self.ids.stats_image.source="images/stats.png"
        pass



class ScrollViewExample(ScrollView):
    id = StringProperty()
    def __init__(self,**kwargs):
        super().__init__(**kwargs)
        # print(self.menu)
        # self.menu = "pizza"
        # if self.menu:
        #     pass
        # else:
        #     self.menu = ""
        # print(self.menu)

    def on_menu(self):
        # print(f"SELF.ID: {self.id}")
        # print(f"SELF.MENU: {self.menu}")
        pass
    #     print("INIT")
    #     super().__init__(**kwargs)
    #     self.orientation = "lr-tb"

    def hide_widget(self,wid, dohide=True):
        if hasattr(wid, 'saved_attrs'):
            if not dohide:
                wid.height, wid.width, wid.size_hint_x, wid.size_hint_y, wid.opacity, wid.disabled = wid.saved_attrs
                # wid.opacity = wid.saved_attrs

                del wid.saved_attrs
        elif dohide:
            wid.saved_attrs = wid.height, wid.width, wid.size_hint_x, wid.size_hint_y, wid.opacity, wid.disabled
            # wid.saved_attrs = wid.opacity
            wid.height, wid.width, wid.size_hint_x, wid.size_hint_y, wid.opacity, wid.disabled = 0, 0, None, None, 0, True
            # wid.opacity  = 0



def singleton(class_):
    instances = {}
    def getinstance(*args,**kwargs):
        if class_ not in instances:
            instances[class_] = class_(*args,**kwargs)
        return instances[class_]
    return getinstance

@singleton
class ScrollViewStats(ScrollViewExample):
    # _instance = None
    # def __call__(cls, *args, **kw):
    #    obj = cls.__new__(cls, *args, **kw)
    #    if "__no_builder" in kw:
    #        del kw["__no_builder"]
    #    obj.__init__(*args, **kw)
    #    return obj
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.hide_widget(self,dohide=True)

    # def __new__(cls,):
    #     if cls._instance is None:
    #         cls._instance = super(ScrollViewStats, cls).__new__(cls)
    #     return cls._instance
    

@singleton
class ScrollViewInv(ScrollViewExample):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.hide_widget(self,dohide=False)


@singleton
class ScrollViewQuests(ScrollViewExample):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.hide_widget(self,dohide=True)

@singleton
class ScrollViewSettings(ScrollViewExample):
    # instance = None
    # def __new__(cls):
    #     if cls.instance is None:
    #         cls.instance = super().__new__(cls)
    #     return cls.instance
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.hide_widget(self,dohide=True)




class BoxLayoutHoldingScrollViews(BoxLayout):
    # def do_layout(self, *largs):
    #     if BardcodeApp.activeMenu == "Inv":
    #         self.hide_widget(self.ids.scrollViewStats.id,dohide=True)
    #         self.hide_widget(self.ids.scrollViewInv.id,dohide=False)
    #         self.hide_widget(self.ids.scrollViewQuests.id,dohide=True)

    def hide_widget(self,wid, dohide=True):
        if hasattr(wid, 'saved_attrs'):
            if not dohide:
                wid.height, wid.width, wid.size_hint_x, wid.size_hint_y, wid.opacity, wid.disabled = wid.saved_attrs
                # wid.opacity = wid.saved_attrs

                del wid.saved_attrs
        elif dohide:
            wid.saved_attrs = wid.height, wid.width, wid.size_hint_x, wid.size_hint_y, wid.opacity, wid.disabled
            # wid.saved_attrs = wid.opacity
            wid.height, wid.width, wid.size_hint_x, wid.size_hint_y, wid.opacity, wid.disabled = 0, 0, None, None, 0, True
            # wid.opacity  = 0

class BackgroundButton(ButtonBehavior, Label):
    def on_press(self):
        # print(f"BackgroundButton:on_press -- {self.text}")
        if self.text == "BRING this with me":
            print(f"***BUTTON PRESSED: {self.text}")
            print(f"BardcodeApp.discoveryName: {BardcodeApp.discoveryName}")
            print(f"BardcodeApp.discoveryTable: {BardcodeApp.discoveryTable}")
            # print(f"add this to inventory --> pI.addToInventory({BardcodeApp.discoveryName}, {BardcodeApp.discoveryTable})")
            pI = playerInventory.PlayerInventory()
            # print(f"StackLayoutExample().ids['StackLayoutExampleInv']: {StackLayoutExample().on_menu(StackLayoutExample.ids.StackLayoutExampleInv)}")
            # stack_inv = App.root.ids.StackLayoutExampleInv
            pI.addToInventory(BardcodeApp.discoveryName, BardcodeApp.discoveryTable)
            print(f'  PRINTING INVENTORY AFTER pI.addToInventory:\n{pI.fetchInventory()}\n  END PRINTING INVENTORY')
            # HOW TO UPDATE INVENTORY ITEMS?
            # on_menu prints out inv correctly, but it doesn't seem to print updated count. Maybe order is wrong and inventory is being updated after inventory UI is updated.
            
            
            # gridInv = GridLayoutInv()
            # gridInv.on_menu(any,any)


            # gridInv.clear_children()
            # gridInv.clear_widgets()

            """
            IF app.active_menu == "Inv":
                requery the db
                clear widgets
                add widgets
            ELSE:
                # we don't need to visually update anything yet.
            """


            # sVI = ScrollViewInv()

            # StackLayoutInv.on_menu(any,any,any)

            # UPDATE INVENTORY
            # print(f"creating stackLayoutInv")
            
            # sLI = StackLayoutInv()
            # sLI.test_add_widget()
            # sLI.clear_children()

            # test_btn = Button(text="TESTING ON_PRESS add widget",pos_hint={"x":.15},size_hint=(.7,None),size=(1,dp(40)))
            # sLI.add_widget(test_btn)
            # BLIND UPDATE
            # 1. clear widgets
            
            # 2. add widgets
        elif self.text == "LEAVE this behind":
            # print("not adding this to inventory, leaving it behind")
            # sLI = StackLayoutInv()
            # sLI.print_children()
            pass
        elif self.text == "ADD to quest log":
            pass
        elif self.text == "REJECT this quest":
            pass



    def __init__(self, **kwargs):
        super().__init__(**kwargs)

    

class IconButton(ButtonBehavior, Image): ## ANCHOR layout > Button > Image
    # background_color= StringProperty()
    def on_press(self):
        #print(f"IconButton:on_press -- {self.text}")
        src = self.source
        src_press = src[:-4] + "_pressed" + src[-4:]
        self.source = src_press
        
        # print(self.parent)
        pass

    def on_release(self):
        src = self.source
        src_release = src[:-12] + src[-4:]
        self.source = src_release
        pass


    def __init__(self, **kwargs):
        super().__init__(**kwargs)

               
class ColorLabel(Label):
    bgcolor = ListProperty([0, 0, 0, 0])
    def __init__(self, **kwargs):
        super(ColorLabel, self).__init__(**kwargs)

        with self.canvas.before:
            r, g, b, a = self.bgcolor
            Color(r, g, b, a)
            self.rect = Rectangle(
                            size=self.size,
                            pos=self.pos)
            self.bind(size=self._update_rect,
                      pos=self._update_rect)

    def _update_rect(self, instance, value):
        self.rect.pos = instance.pos
        self.rect.size = instance.size

class StackLayoutExample(StackLayout):
    showing = StringProperty()
    menu = StringProperty()
    id = StringProperty()

    def __init__(self,**kwargs):
        # print("INIT")
        # super(StackLayoutExample,self).__init__(**kwargs) # 
        super().__init__(**kwargs)
        self.orientation = "lr-tb"
        


    def on_menu(self,instance,value):
        # print("IN FUNCTION StackLayoutExample.on_menu()")
        # print(f"StackLayoutExample:SELF.MENU == {self.menu}")
        # print(self.menu)
        if self.menu == "Inv":
            # print("StackLayoutExample.on_menu()")
            stackLI = GridLayoutInv()
            stackLI.on_menu()
        elif self.menu == "Quests":
            # print("Show quests")
            list = ['Quest'] 
            for each in list:
                # print(each)
                b = Button(text=str(each),size_hint=(1,None),size=(1,dp(40)),background_color="0000ff")
                self.add_widget(b)
            # should quests be in player inventory?

        elif self.menu == "Stats":
            # print("Show stats")
            list = ['Stats','Stats','Stats']
            for each in list:
                # print(each)
                b = Button(text=str(each),size_hint=(1,None),size=(1,dp(40)),background_color="ff00ff")
                self.add_widget(b)


    def labelPressed(self):
        # print("Label has been pressed")
        # print(f"label '' '' has been pressed")
        pass

    def icon_button_pressed(self,instance):
        print("PRESSED")
        pass

    def icon_button_released(self,instance):
        print("RELEASED")
        pass
        
    def update(self):
        print("StackLayoutExample:update()")
        list = []
        # self.clear_widgets()
        if App.showing == self.menu:
            self.visibility = True
            self.hide_widget(self.id,False)
        else:
            self.visibility = False
            self.hide_widget(self.id,True)

    def clear_widgets(self, children=None):
        print("StackLayoutExample:clear_widgets()")
        return super().clear_widgets(children)


    def do_layout(self, *largs):
        # print("StackLayoutExample:do_layout")
        
        super().do_layout(*largs)
        # print("DO LAYOUT")
        # print(f'\t*largs: {largs}')
        # self.showing = widget.value
        if type(largs[0]) != float:
            self.showing = largs[0].value
            # print(f"self.showing: {self.showing}")
            self.update()
            if self.showing == "Inv":
                print("INV")
                # b = Button(text="ADDING",size_hint=(1,None),size=(1,dp(40)))
                # self.add_widget(b)
            else:
                print(f'StackLayoutExample:do_layout(): self.showing: {self.showing}')
                # self.orientation = "lr-tb"
                # for i in range(0,100):
                #     #size = dp(100)
                #     #b = Button(text=str(i+1),size_hint=(None,None),size=(size,size))
                #     b = Button(text=str(i+1),size_hint=(1,None),size=(1,dp(40)))
                #     self.add_widget(b)

    def hide_widget(self,wid, dohide=True):
        if hasattr(wid, 'saved_attrs'):
            if not dohide:
                wid.height, wid.width, wid.size_hint_x, wid.size_hint_y, wid.opacity, wid.disabled = wid.saved_attrs
                # wid.opacity = wid.saved_attrs

                del wid.saved_attrs
        elif dohide:
            wid.saved_attrs = wid.height, wid.width, wid.size_hint_x, wid.size_hint_y, wid.opacity, wid.disabled
            # wid.saved_attrs = wid.opacity
            wid.height, wid.width, wid.size_hint_x, wid.size_hint_y, wid.opacity, wid.disabled = 0, 0, None, None, 0, True
            # wid.opacity  = 0
    
@singleton
class StackLayoutStats(StackLayoutExample):
    instance = None
    uniqueItemCount = -1
    inventory = {}


    def __init__(self,**kwargs):
        print("StackLayoutStats.__init__()")
        # super(StackLayoutStats,self).__init__(**kwargs) # 
        super().__init__(**kwargs)
        # self.orientation = "lr-tb"
        # self.on_menu(any,any)
    

    def update(self):
            print("StackLayoutStats:update()")
            list = []
            # self.clear_widgets()
            if App.showing == self.menu:
                self.visibility = True
                self.hide_widget(self.id,False)
            else:
                self.visibility = False
                self.hide_widget(self.id,True)

    pass

@singleton
class StackLayoutInv(StackLayoutExample):
    instance = None
    uniqueItemCount = -1
    inventory = {}


    def __init__(self,**kwargs):
        print("StackLayoutInv.__init__()")
        # super(StackLayoutInv,self).__init__(**kwargs) # 
        super().__init__(**kwargs)
        self.orientation = "lr-tb"
        self.on_menu(any,any)

    def on_menu(self,instance,value):
        print("StackLayoutInv.on_menu()")
        color_map = {
                    'weapon': 'ff0000'
                    ,'armor': 'ffa500'
                    ,'consumable': 'ffff00'
                    ,'misc': '00ff00'
                }
        icon_map = {
            'weapon': 'images/cursor_blade2.png'
            ,'armor': 'images/armor_icon.png'
            ,'consumable': 'images/consumable_icon.png'
            ,'misc': 'images/misc_icon.png'
        }
        list = playerInventory.PlayerInventory().fetchInventory()
        self.clear_widgets()
        for each in list:
            print(f"StackLayoutInv.on_menu() --> adding widget to inv: {each}")
            b_icon = IconButton(source=icon_map[each[2]],pos_hint={"left":1},size_hint=(.15,None),size=(1,dp(40)))#,color=color_map[each[2]])
            b_name = Button(text=str(f"{str(each[1])}"),pos_hint={"x":.15},size_hint=(.7,None),size=(1,dp(40)),background_color=color_map[each[2]])
            b_count = Button(text=str(f"x{each[3]}"),pos_hint={"right":1},size_hint=(.15,None),size=(1,dp(40)),background_color=color_map[each[2]])
            
            b_icon.bind(on_press=self.icon_button_pressed)
            b_icon.bind(on_release=self.icon_button_released)

            self.add_widget(b_icon)
            self.add_widget(b_name)
            self.add_widget(b_count)


            
    def on_press(self):
        print("ON_PRESS")
            
    def labelPressed(self):
        print("Label has been pressed")
        print(f"label '' '' has been pressed")

    def icon_button_pressed(self,instance):
        print("PRESSED")

    def icon_button_released(self,instance):
        print("RELEASED")
        
    def update(self):
        print("StackLayoutInv:update()")
        if App.showing == self.menu:
            self.visibility = True
            self.hide_widget(self.id,False)
        else:
            self.visibility = False
            self.hide_widget(self.id,True)


    # def clear_widgets(self, children=None):
    #     print("StackLayoutInv:clear_widgets()")
    #     return super().clear_widgets(children)

    def clear_children(self):
        for child in [child for child in self.children]:
            print(f"StackLayoutInv.clear_children --> child: {child}")
            self.remove_widget(child)
        pass

    def print_children(self):
        print("StackLayoutInv.print_children()")
        children_array = []
        for child in [child for child in self.children]:
            children_array.append(child)
        print(children_array)

    def test_add_widget(self):
        print("TESTING ADD WIGET FUNC")
        test_btn = Button(text="TESTING ON_PRESS add widget",pos_hint={"x":.15},size_hint=(.7,None),size=(1,dp(40)))
        self.add_widget(test_btn)

    def do_layout(self, *largs):
        # print("StackLayoutExample:do_layout")
        
        super().do_layout(*largs)
        if type(largs[0]) != float:
            self.showing = largs[0].value
            # print(f"self.showing: {self.showing}")
            self.update()
            if self.showing == "Inv":
                print("INV")
                # b = Button(text="ADDING",size_hint=(1,None),size=(1,dp(40)))
                # self.add_widget(b)
            else:
                print(f'StackLayoutExample:do_layout(): self.showing: {self.showing}')
                # self.orientation = "lr-tb"
                # for i in range(0,100):
                #     #size = dp(100)
                #     #b = Button(text=str(i+1),size_hint=(None,None),size=(size,size))
                #     b = Button(text=str(i+1),size_hint=(1,None),size=(1,dp(40)))
                #     self.add_widget(b)

    def hide_widget(self,wid, dohide=True):
        if hasattr(wid, 'saved_attrs'):
            if not dohide:
                wid.height, wid.width, wid.size_hint_x, wid.size_hint_y, wid.opacity, wid.disabled = wid.saved_attrs
                # wid.opacity = wid.saved_attrs

                del wid.saved_attrs
        elif dohide:
            wid.saved_attrs = wid.height, wid.width, wid.size_hint_x, wid.size_hint_y, wid.opacity, wid.disabled
            # wid.saved_attrs = wid.opacity
            wid.height, wid.width, wid.size_hint_x, wid.size_hint_y, wid.opacity, wid.disabled = 0, 0, None, None, 0, True
            # wid.opacity  = 0
    
class InventoryItem(BoxLayout,Button):
    itemID = StringProperty()
    itemName = StringProperty()
    table = StringProperty()
    

    def on_press(self):
        print("InventoryIndex.on_press()")
        print(f"itemID: {self.itemID}, itemName: {self.itemName}, table: {self.table}, count: {self.count}")
        
    def on_release(self):
        print("InventoryIndex.on_release()")
        
    def __init__(self,itemID,itemName,table,count, **kwargs):
        super().__init__(**kwargs)
        self.itemID = itemID
        self.itemName = itemName
        self.table = table
        self.count = count        
        
class StatsItem(BoxLayout,Button):
    itemID = StringProperty()
    itemName = StringProperty()
    table = StringProperty()
    

    def on_press(self):
        print("StatsIndex.on_press()")
        print(f"itemID: {self.itemID}, itemName: {self.itemName}, table: {self.table}, count: {self.count}")
        
    def on_release(self):
        print("StatsIndex.on_release()")
        
    def __init__(self,itemID,itemName,table,count, **kwargs):
        super().__init__(**kwargs)
        self.itemID = itemID
        self.itemName = itemName
        self.table = table
        self.count = count     

class GridLayoutExample(GridLayout):
    showing = StringProperty()
    menu = StringProperty()
    id = StringProperty()

    def __init__(self,**kwargs):
        print("GridLayoutExample.__init__()")
        # super(StackLayoutExample,self).__init__(**kwargs) # 
        super().__init__(**kwargs)

    def on_menu(self,instance,value):
        print("IN FUNCTION GridLayoutExample.on_menu()")
        print(f"GridLayoutExample:SELF.MENU == {self.menu}")
        print(self.menu)
        if self.menu == "Inv":
            print("GridLayoutExample.on_menu()")
            stackLI = GridLayoutInv()
            stackLI.on_menu()
            print("Show inv")
            pass
        elif self.menu == "Quests":
            print("Show quests")
            list = ['Quest'] 
            for each in list:
                print(each)
                b = Button(text=str(each),size_hint=(1,None),size=(1,dp(40)),background_color="0000ff")
                self.add_widget(b)
            # should quests be in player inventory?

        elif self.menu == "Stats":
            print("Show stats")
            list = ['Stats','Stats','Stats']
            for each in list:
                print(each)
                b = Button(text=str(each),size_hint=(1,None),size=(1,dp(40)),background_color="ff00ff")
                self.add_widget(b)

    def labelPressed(self):
        print("Label has been pressed")
        print(f"label '' '' has been pressed")

    def icon_button_pressed(self,instance):
        print("PRESSED")

    def icon_button_released(self,instance):
        print("RELEASED")
        
    def update(self):
        print("GridLayoutExample:update()")
        if App.showing == self.menu:
            self.visibility = True
            self.hide_widget(self.id,False)
        else:
            self.visibility = False
            self.hide_widget(self.id,True)

    def clear_widgets(self, children=None):
        print("GridLayoutExample:clear_widgets()")
        return super().clear_widgets(children)

    def do_layout(self, *largs):
        # print("StackLayoutExample:do_layout")
        
        super().do_layout(*largs)
        # self.showing = widget.value
        if type(largs[0]) != float:
            self.showing = largs[0].value
            # print(f"self.showing: {self.showing}")
            self.update()
            if self.showing == "Inv":
                print("INV")
                # b = Button(text="ADDING",size_hint=(1,None),size=(1,dp(40)))
                # self.add_widget(b)
            else:
                print(f'StackLayoutExample:do_layout(): self.showing: {self.showing}')
                # self.orientation = "lr-tb"
                # for i in range(0,100):
                #     #size = dp(100)
                #     #b = Button(text=str(i+1),size_hint=(None,None),size=(size,size))
                #     b = Button(text=str(i+1),size_hint=(1,None),size=(1,dp(40)))
                #     self.add_widget(b)

    def hide_widget(self,wid, dohide=True):
        if hasattr(wid, 'saved_attrs'):
            if not dohide:
                wid.height, wid.width, wid.size_hint_x, wid.size_hint_y, wid.opacity, wid.disabled = wid.saved_attrs
                # wid.opacity = wid.saved_attrs

                del wid.saved_attrs
        elif dohide:
            wid.saved_attrs = wid.height, wid.width, wid.size_hint_x, wid.size_hint_y, wid.opacity, wid.disabled
            # wid.saved_attrs = wid.opacity
            wid.height, wid.width, wid.size_hint_x, wid.size_hint_y, wid.opacity, wid.disabled = 0, 0, None, None, 0, True
            # wid.opacity  = 0


@singleton
class GridLayoutInv(GridLayoutExample):
    instance = None
    uniqueItemCount = -1
    inventory = {}
    

    def __init__(self,**kwargs):
        print("GridLayoutInv.__init__()")
        # super(GridLayoutInv,self).__init__(**kwargs)
        super().__init__(**kwargs)
        self.cols = 1 # CHANGED was 3
        self.on_menu(any,any)


    def addToInv(self):
        pI = playerInventory.PlayerInventory()
        pI.addToInventory(BardcodeApp.discoveryName, BardcodeApp.discoveryTable)

  
    def on_menu(self,instance,value):
        print("GridLayoutInv.on_menu()")
        # color_map = {
        #             'weapon': 'cc863d'
        #             ,'armor': 'cc863d'
        #             ,'consumable': 'cc863d'
        #             ,'misc': 'cc863d'
        #         }
        color_map = {
                    'weapon': 'ff0000'
                    ,'armor': 'ffa500'
                    ,'consumable': 'ffff00'
                    ,'misc': '00ff00'
                }
        icon_map = {
            'weapon': 'images/cursor_blade2.png'
            ,'armor': 'images/armor_icon.png'
            ,'consumable': 'images/consumable_icon.png'
            ,'misc': 'images/misc_icon.png'
        }
        list = playerInventory.PlayerInventory().fetchInventory()
        self.clear_widgets()
        

        for each in list:
            """
            # print(f"StackLayoutInv.on_menu() --> adding widget to inv: {each}")
            b_icon = IconButton(source=icon_map[each[2]],pos_hint={"left":1},size_hint=(.15,None),size=(1,dp(40)))#,color=color_map[each[2]])
            b_name = Button(text=str(f"{str(each[1])}"),pos_hint={"x":.15},size_hint=(.7,None),size=(1,dp(40)),background_color=color_map[each[2]])
            b_count = Button(text=str(f"x{each[3]}"),pos_hint={"right":1},size_hint=(.15,None),size=(1,dp(40)),background_color=color_map[each[2]])
            
            b_icon.bind(on_press=self.icon_button_pressed)
            b_icon.bind(on_release=self.icon_button_released)
            #bind info here?


            self.add_widget(b_icon)
            self.add_widget(b_name)
            self.add_widget(b_count)
            """

            # b_name = Button(text=str(f"{str(each[1])}"),pos_hint={"x":.15},size_hint=(.7,None),size=(1,dp(40)),background_color=color_map[each[2]])
            # b_name.add_widget(Label(text="TESTING"))
            # self.add_widget(b_name)

            invItem = InventoryItem(pos_hint={"x":.15},size_hint=(.7,None),size=(1,dp(40)),background_color=color_map[each[2]],itemID=each[0],itemName=each[1],table=each[2],count=each[3])
            # icon_anchor = AnchorLayout(anchor_x='left',anchor_y='center')
            # name_anchor = AnchorLayout(anchor_x='center',anchor_y='center')
            # count_anchor = AnchorLayout(anchor_x='right',anchor_y='center')
            b_name = Label(text=str(f"{str(each[1])}"),pos_hint={"x":.15},size_hint=(.7,None),size=(1,dp(40)))
            b_icon = Image(source=icon_map[each[2]],pos_hint={"left":1},size_hint=(.15,None),size=(1,dp(40)))#,color=color_map[each[2]])
            b_count = Label(text=str(f"x{each[3]}"),pos_hint={"right":1},size_hint=(.15,None),size=(1,dp(40)))
            invItem.add_widget(b_icon)
            # invItem.add_widget(icon_anchor)
            
            invItem.add_widget(b_name)
            invItem.add_widget(b_count)
            
            # invItem.add_widget(name_anchor)
            # invItem.add_widget(count_anchor)



            # invItem.add_widget(Label(text="TESTING",text_size = self.size, halign="left", valign="middle"))
            self.add_widget(invItem)

    def on_press(self):
        print("GridLayoutInv.on_press()")

    def labelPressed(self):
        print("Label has been pressed")

    def icon_button_pressed(self,instance):
        print("PRESSED")

    def icon_button_released(self,instance):
        print("RELEASED")
        
    def update(self):
        print("StackLayoutInv:update()")
        if App.showing == self.menu:
            self.visibility = True
            self.hide_widget(self.id,False)
        else:
            self.visibility = False
            self.hide_widget(self.id,True)


    # def clear_widgets(self, children=None):
    #     print("StackLayoutInv:clear_widgets()")
    #     return super().clear_widgets(children)

    def clear_children(self):
        for child in [child for child in self.children]:
            # print(f"StackLayoutInv.clear_children --> child: {child}")
            self.remove_widget(child)
        pass

    def print_children(self):
        print("StackLayoutInv.print_children()")
        children_array = []
        for child in [child for child in self.children]:
            children_array.append(child)

    def test_add_widget(self):
        print("TESTING ADD WIGET FUNC")
        test_btn = Button(text="TESTING ON_PRESS add widget",pos_hint={"x":.15},size_hint=(.7,None),size=(1,dp(40)))
        self.add_widget(test_btn)

    def do_layout(self, *largs):
        # print("StackLayoutExample:do_layout")
        
        super().do_layout(*largs)
        if type(largs[0]) != float:
            self.showing = largs[0].value
            # print(f"self.showing: {self.showing}")
            self.update()
            if self.showing == "Inv":
                print("INV")
                # b = Button(text="ADDING",size_hint=(1,None),size=(1,dp(40)))
                # self.add_widget(b)
            else:
                print(f'StackLayoutExample:do_layout(): self.showing: {self.showing}')
                # self.orientation = "lr-tb"
                # for i in range(0,100):
                #     #size = dp(100)
                #     #b = Button(text=str(i+1),size_hint=(None,None),size=(size,size))
                #     b = Button(text=str(i+1),size_hint=(1,None),size=(1,dp(40)))
                #     self.add_widget(b)

    def hide_widget(self,wid, dohide=True):
        if hasattr(wid, 'saved_attrs'):
            if not dohide:
                wid.height, wid.width, wid.size_hint_x, wid.size_hint_y, wid.opacity, wid.disabled = wid.saved_attrs
                # wid.opacity = wid.saved_attrs

                del wid.saved_attrs
        elif dohide:
            wid.saved_attrs = wid.height, wid.width, wid.size_hint_x, wid.size_hint_y, wid.opacity, wid.disabled
            # wid.saved_attrs = wid.opacity
            wid.height, wid.width, wid.size_hint_x, wid.size_hint_y, wid.opacity, wid.disabled = 0, 0, None, None, 0, True
            # wid.opacity  = 0
            

@singleton
class GridLayoutStats(GridLayoutExample):
    def __init__(self,**kwargs):
        print("GridLayoutStats.__init__()")
        # super(GridLayoutInv,self).__init__(**kwargs)
        super().__init__(**kwargs)
        self.cols = 1 # CHANGED was 3
        self.on_menu(any,any)
    
    def on_menu(self,instance,value):
        print("GridLayoutStats.on_menu()")
        # color_map = {
        #             'weapon': 'cc863d'
        #             ,'armor': 'cc863d'
        #             ,'consumable': 'cc863d'
        #             ,'misc': 'cc863d'
        #         }
        color_map = {
                    'attack': 'ff0000'
                    ,'defense': 'ffa500'
                    ,'health': 'ffff00'
                    
                    ,'misc': '00ff00'
                }
        icon_map = {
            'attack': 'images/cursor_blade2.png'
            ,'defense': 'images/armor_icon.png'
            ,'health': 'images/consumable_icon.png'
            
            ,'misc': 'images/misc_icon.png'
        }
        list = playerStats.PlayerStats().fetchStats()
        self.clear_widgets()
        for each in list:\

            statsItem = InventoryItem(pos_hint={"x":.15},size_hint=(.7,None),size=(1,dp(40)),background_color=color_map[each[2]],itemID=each[0],itemName=each[1],table=each[2],count=each[3])
            b_name = Label(text=str(f"{str(each[1])}"),pos_hint={"x":.15},size_hint=(.7,None),size=(1,dp(40)))
            b_icon = Image(source=icon_map[each[2]],pos_hint={"left":1},size_hint=(.15,None),size=(1,dp(40)))#,color=color_map[each[2]])
            b_count = Label(text=str(f"x{each[3]}"),pos_hint={"right":1},size_hint=(.15,None),size=(1,dp(40)))
            statsItem.add_widget(b_icon)
            # invItem.add_widget(icon_anchor)
            
            statsItem.add_widget(b_name)
            statsItem.add_widget(b_count)
            
            # invItem.add_widget(name_anchor)
            # invItem.add_widget(count_anchor)



            # invItem.add_widget(Label(text="TESTING",text_size = self.size, halign="left", valign="middle"))
            self.add_widget(statsItem)
            
    def on_press(self):
        print("GridLayoutInv.on_press()")

    def labelPressed(self):
        print("Label has been pressed")

    def icon_button_pressed(self,instance):
        print("PRESSED")

    def icon_button_released(self,instance):
        print("RELEASED")
        
    def update(self):
        print("StackLayoutInv:update()")
        if App.showing == self.menu:
            self.visibility = True
            self.hide_widget(self.id,False)
        else:
            self.visibility = False
            self.hide_widget(self.id,True)


    # def clear_widgets(self, children=None):
    #     print("StackLayoutInv:clear_widgets()")
    #     return super().clear_widgets(children)

    def clear_children(self):
        for child in [child for child in self.children]:
            # print(f"StackLayoutInv.clear_children --> child: {child}")
            self.remove_widget(child)
        pass

    def print_children(self):
        print("StackLayoutInv.print_children()")
        children_array = []
        for child in [child for child in self.children]:
            children_array.append(child)

    def test_add_widget(self):
        print("TESTING ADD WIGET FUNC")
        test_btn = Button(text="TESTING ON_PRESS add widget",pos_hint={"x":.15},size_hint=(.7,None),size=(1,dp(40)))
        self.add_widget(test_btn)

    def do_layout(self, *largs):
        # print("StackLayoutExample:do_layout")
        
        super().do_layout(*largs)
        if type(largs[0]) != float:
            self.showing = largs[0].value
            # print(f"self.showing: {self.showing}")
            self.update()
            if self.showing == "Inv":
                print("INV")
                # b = Button(text="ADDING",size_hint=(1,None),size=(1,dp(40)))
                # self.add_widget(b)
            else:
                print(f'StackLayoutExample:do_layout(): self.showing: {self.showing}')
                # self.orientation = "lr-tb"
                # for i in range(0,100):
                #     #size = dp(100)
                #     #b = Button(text=str(i+1),size_hint=(None,None),size=(size,size))
                #     b = Button(text=str(i+1),size_hint=(1,None),size=(1,dp(40)))
                #     self.add_widget(b)

@singleton
class GridLayoutQuests(GridLayoutExample):
    instance = None
    uniqueItemCount = -1
    inventory = {}
    

    def __init__(self,**kwargs):
        print("GridLayoutInv.__init__()")
        # super(GridLayoutInv,self).__init__(**kwargs)
        super().__init__(**kwargs)
        self.cols = 1 # CHANGED was 3
        self.on_menu(any,any)


    def addToInv(self):
        pI = playerInventory.PlayerInventory()
        pI.addToInventory(BardcodeApp.discoveryName, BardcodeApp.discoveryTable)

    
    def on_menu(self,instance,value):
        print("GridLayoutInv.on_menu()")
        # color_map = {
        #             'weapon': 'cc863d'
        #             ,'armor': 'cc863d'
        #             ,'consumable': 'cc863d'
        #             ,'misc': 'cc863d'
        #         }
        color_map = {
                    'weapon': 'ff0000'
                    ,'armor': 'ffa500'
                    ,'consumable': 'ffff00'
                    ,'misc': '00ff00'
                }
        icon_map = {
            'weapon': 'images/cursor_blade2.png'
            ,'armor': 'images/armor_icon.png'
            ,'consumable': 'images/consumable_icon.png'
            ,'misc': 'images/misc_icon.png'
        }
        list = playerInventory.PlayerInventory().fetchInventory()
        self.clear_widgets()
        

        for each in list:
            """
            # print(f"StackLayoutInv.on_menu() --> adding widget to inv: {each}")
            b_icon = IconButton(source=icon_map[each[2]],pos_hint={"left":1},size_hint=(.15,None),size=(1,dp(40)))#,color=color_map[each[2]])
            b_name = Button(text=str(f"{str(each[1])}"),pos_hint={"x":.15},size_hint=(.7,None),size=(1,dp(40)),background_color=color_map[each[2]])
            b_count = Button(text=str(f"x{each[3]}"),pos_hint={"right":1},size_hint=(.15,None),size=(1,dp(40)),background_color=color_map[each[2]])
            
            b_icon.bind(on_press=self.icon_button_pressed)
            b_icon.bind(on_release=self.icon_button_released)
            #bind info here?


            self.add_widget(b_icon)
            self.add_widget(b_name)
            self.add_widget(b_count)
            """

            # b_name = Button(text=str(f"{str(each[1])}"),pos_hint={"x":.15},size_hint=(.7,None),size=(1,dp(40)),background_color=color_map[each[2]])
            # b_name.add_widget(Label(text="TESTING"))
            # self.add_widget(b_name)

            invItem = InventoryItem(pos_hint={"x":.15},size_hint=(.7,None),size=(1,dp(40)),background_color=color_map[each[2]],itemID=each[0],itemName=each[1],table=each[2],count=each[3])
            # icon_anchor = AnchorLayout(anchor_x='left',anchor_y='center')
            # name_anchor = AnchorLayout(anchor_x='center',anchor_y='center')
            # count_anchor = AnchorLayout(anchor_x='right',anchor_y='center')
            b_name = Label(text=str(f"{str(each[1])}"),pos_hint={"x":.15},size_hint=(.7,None),size=(1,dp(40)))
            b_icon = Image(source=icon_map[each[2]],pos_hint={"left":1},size_hint=(.15,None),size=(1,dp(40)))#,color=color_map[each[2]])
            b_count = Label(text=str(f"x{each[3]}"),pos_hint={"right":1},size_hint=(.15,None),size=(1,dp(40)))
            invItem.add_widget(b_icon)
            # invItem.add_widget(icon_anchor)
            
            invItem.add_widget(b_name)
            invItem.add_widget(b_count)
            
            # invItem.add_widget(name_anchor)
            # invItem.add_widget(count_anchor)



            # invItem.add_widget(Label(text="TESTING",text_size = self.size, halign="left", valign="middle"))
            self.add_widget(invItem)

    def on_press(self):
        print("GridLayoutInv.on_press()")

    def labelPressed(self):
        print("Label has been pressed")

    def icon_button_pressed(self,instance):
        print("PRESSED")

    def icon_button_released(self,instance):
        print("RELEASED")
        
    def update(self):
        print("StackLayoutInv:update()")
        if App.showing == self.menu:
            self.visibility = True
            self.hide_widget(self.id,False)
        else:
            self.visibility = False
            self.hide_widget(self.id,True)


    # def clear_widgets(self, children=None):
    #     print("StackLayoutInv:clear_widgets()")
    #     return super().clear_widgets(children)

    def clear_children(self):
        for child in [child for child in self.children]:
            # print(f"StackLayoutInv.clear_children --> child: {child}")
            self.remove_widget(child)
        pass

    def print_children(self):
        print("StackLayoutInv.print_children()")
        children_array = []
        for child in [child for child in self.children]:
            children_array.append(child)

    def test_add_widget(self):
        print("TESTING ADD WIGET FUNC")
        test_btn = Button(text="TESTING ON_PRESS add widget",pos_hint={"x":.15},size_hint=(.7,None),size=(1,dp(40)))
        self.add_widget(test_btn)

    def do_layout(self, *largs):
        # print("StackLayoutExample:do_layout")
        
        super().do_layout(*largs)
        if type(largs[0]) != float:
            self.showing = largs[0].value
            # print(f"self.showing: {self.showing}")
            self.update()
            if self.showing == "Inv":
                print("INV")
                # b = Button(text="ADDING",size_hint=(1,None),size=(1,dp(40)))
                # self.add_widget(b)
            else:
                print(f'StackLayoutExample:do_layout(): self.showing: {self.showing}')
                # self.orientation = "lr-tb"
                # for i in range(0,100):
                #     #size = dp(100)
                #     #b = Button(text=str(i+1),size_hint=(None,None),size=(size,size))
                #     b = Button(text=str(i+1),size_hint=(1,None),size=(1,dp(40)))
                #     self.add_widget(b)

    def hide_widget(self,wid, dohide=True):
        if hasattr(wid, 'saved_attrs'):
            if not dohide:
                wid.height, wid.width, wid.size_hint_x, wid.size_hint_y, wid.opacity, wid.disabled = wid.saved_attrs
                # wid.opacity = wid.saved_attrs

                del wid.saved_attrs
        elif dohide:
            wid.saved_attrs = wid.height, wid.width, wid.size_hint_x, wid.size_hint_y, wid.opacity, wid.disabled
            # wid.saved_attrs = wid.opacity
            wid.height, wid.width, wid.size_hint_x, wid.size_hint_y, wid.opacity, wid.disabled = 0, 0, None, None, 0, True
            # wid.opacity  = 0
                

class StackLayoutQuests(StackLayoutExample):
    pass
class StackLayoutSettings(StackLayoutExample):
    pass
class AnchorLayoutExample(AnchorLayout):
    pass
class StackLayoutIndex(BackgroundButton):
    pass


class BoxLayoutExample(BoxLayout):
    
    my_text = StringProperty("How many clicks?")
    count = 0
    validated_text = StringProperty('B A R D C O D E')
    # slider_value_txt = StringProperty("50")
    count_enabled = BooleanProperty(False)
    discoveryName = StringProperty()
    discoveryTable = StringProperty()

    def __init__(self, **kwargs):
        super().__init__(**kwargs)



    def on_toggle_button_state(self,widget):
        print(f"toggle state: {widget.state}")
        if widget.state == "down":
            widget.text = "ON"
            self.count_enabled = True
        else:
            widget.text = "OFF"
            self.count_enabled = False


    def on_inv_button_click(self):
        print("on_inv_button_click(self)")
        inv = playerInventory.PlayerInventory()
        print(inv.fetchInventory())



    def on_switch_active(self,widget):
        print(f"Switch: {widget.active}")

    # def on_slider_touch_up(self,widget):
    #     # print(widget.value)
    #     pass
    # def on_slider_value(self,widget):
    #     # self.slider_value_txt = str(int(widget.value))
    #     # print(f"Slider Value: {int(widget.value)}")
    #     pass
    def stats_pressed(self):
        # self.ids.stats_image.source="images/stats_pressed.png"
        pass

    def stats_released(self):
        # self.ids.stats_image.source="images/stats.png"
        pass
    def on_text_validate(self,widget):
        self.validated_text = widget.text
        self.focus = True
        gen = discoveryGen.discovery()
        
        discoveryName, discoveryTable = gen.generateTable(self.validated_text)
        BardcodeApp.discoveryName = discoveryName
        BardcodeApp.discoveryTable = discoveryTable
        fetchD = gen.fetchDiscovery(discoveryName, discoveryTable)
        self.discoveryName, self.discoveryTable = discoveryName, discoveryTable
        
        discoveredNothing = False
        if discoveryTable == 'weapon':
            dI = discoveryGen.DiscoveryWeapon(*fetchD)
            self.validated_text = (f'CONGRATS, you found a new weapon, a [color=ff0000]{dI.title}[/color]!\n\n{dI.description}')
        elif discoveryTable == 'armor':
            dI = discoveryGen.DiscoveryArmor(*fetchD)
            self.validated_text = (f'CONGRATS, you found some new armor, a [color=ffa500]{dI.title}[/color]!\n\n{dI.description}')
        elif discoveryTable == 'consumable':
            dI = discoveryGen.DiscoveryConsumable(*fetchD)
            self.validated_text = (f'CONGRATS, you found some consumables, a [color=ffff00]{dI.title}[/color]!\n\n{dI.description}')
        elif discoveryTable == 'misc':
            dI = discoveryGen.DiscoveryMisc(*fetchD)
            self.validated_text = (f'CONGRATS, you found a [color=00ff00]{dI.title}[/color]!\n\n{dI.description}')
        elif discoveryTable == 'quest':
            dI = discoveryGen.DiscoveryQuest(*fetchD)
            self.validated_text = (f'WOAH, you found the quest: [color=0000ff]{dI.title}[/color]!\n\n{dI.description}')
        elif discoveryTable == 'encounter':
            dI = discoveryGen.DiscoveryEncounter(*fetchD)
            self.validated_text = (f'You stumble upon [color=ff00ff]{dI.name}[/color]!\n\n{dI.description}, I should make the Encounter and referenced tables')
        else:
            discoveredNothing = True # Discovered 'nothing'
            self.validated_text = ('You found nothing...\n\ntry again?')

        if discoveredNothing == False: # Discovered something (not 'nothing')
            if discoveryTable in ('weapon', 'armor', 'consumable', 'misc'):
                BardcodeApp.hide_widget(self,self.ids.boxlayout_bringLeave,dohide=False)
                BardcodeApp.hide_widget(self,self.ids.my_text_input,dohide=True)
            elif discoveryTable in ('quest'):
                BardcodeApp.hide_widget(self,self.ids.boxlayout_addQuestIgnore,dohide=False)
                BardcodeApp.hide_widget(self,self.ids.my_text_input,dohide=True)
        else:
            BardcodeApp.hide_widget(self,self.ids.boxlayout_bringLeave,dohide=True)
            BardcodeApp.hide_widget(self,self.ids.boxlayout_addQuestIgnore,dohide=True)
            BardcodeApp.hide_widget(self,self.ids.my_text_input,dohide=False)

        widget.text = ""
    """    def __init__(self,**kwargs):
        super().__init__(**kwargs)
        self.orientation = "vertical"
        b1 = Button(text="A")
        b2 = Button(text="B")
        b3 = Button(text="C")
        self.add_widget(b1)
        self.add_widget(b2)
        self.add_widget(b3)
    """
        
            
    pass


class MainWidget(Widget):
    pass

# need to have "App" suffix AND reference
class BardcodeApp(App):
    activeMenu = "Inv"
    discoveryName = ""
    discoveryTable = ""
    def build(self):
        # self.icon = 'images/sword_pixel.png'
        # print("****BUILD*******")
        pass

    def on_stats_button_click(self):
        # print("on_stats_button_click(self)")
        self.activeMenu = "Stats"

    def on_inv_button_click(self):
        # print("on_inv_button_click(self)")
        inv = playerInventory.PlayerInventory()
        # print(inv.fetchInventory())
        self.activeMenu = "Inv"
        # self.hide_widget("scrollViewInv",dohide=False)
        # self.hide_widget("scrollViewStats",dohide=True)
        # self.hide_widget("scrollViewQuests",dohide=True)
        # self.hide_widget("Label1",dohide=False) #doesnt work


    def on_quests_button_click(self):
        # print("on_quests_button_click(self)")
        self.activeMenu = "Quests"
        # self.hide_widget("Label1",dohide=True) #doesnt work

    def on_settings_button_click(self):
        # print('on_settings_button_click(self)')
        self.activeMenu = "Settings"


    def hide_widget(self,wid, dohide=True):
            if hasattr(wid, 'saved_attrs'):
                if not dohide:
                    wid.height, wid.width, wid.size_hint_x, wid.size_hint_y, wid.opacity, wid.disabled = wid.saved_attrs
                    # wid.opacity = wid.saved_attrs

                    del wid.saved_attrs
            elif dohide:
                wid.saved_attrs = wid.height, wid.width, wid.size_hint_x, wid.size_hint_y, wid.opacity, wid.disabled
                # wid.saved_attrs = wid.opacity
                wid.height, wid.width, wid.size_hint_x, wid.size_hint_y, wid.opacity, wid.disabled = 0, 0, None, None, 0, True
                # wid.opacity  = 0
    
    


if __name__ == '__main__':
    logging.basicConfig(filename='Bardcode.log', level=logging.INFO)
    logger.info('Started.')
    BardcodeApp().run()
    logger.info('Finished.')

