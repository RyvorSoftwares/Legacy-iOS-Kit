#import <UIKit/UIKit.h>
#import "LIKCore.h"
#import "LIKUI.h"
#import "LIKNetwork.h"
#import "LIKSecrets.h"
#import "LIKDiscovery.h"
@interface DemoController : UIViewController
@end
@implementation DemoController
- (void)viewDidLoad {
    [super viewDidLoad];
    LIKPalette *p = [LIKPalette darkPalette]; self.view.backgroundColor = p.background;
    LIKPreferences *settings = [[LIKPreferences alloc] initWithDefaults:[NSUserDefaults standardUserDefaults] namespace:@"demo"];
    NSInteger count = [[settings objectForKey:@"launches"] integerValue] + 1;
    [settings setObject:@(count) forKey:@"launches"];
    LIKKeychain *store = [[LIKKeychain alloc] initWithService:@"uk.co.ryvor.legacyioskit.demo"];
    NSData *expected = [@"test-only" dataUsingEncoding:NSUTF8StringEncoding];
    OSStatus status = [store saveData:expected forKey:@"smoke"];
    OSStatus readStatus = errSecSuccess;
    NSData *value = [store dataForKey:@"smoke" status:&readStatus];
    OSStatus removed = [store removeDataForKey:@"smoke"];
    BOOL keychainOK = status == errSecSuccess && readStatus == errSecSuccess && [value isEqual:expected] && removed == errSecSuccess;
    UILabel *label = LIKLabel([NSString stringWithFormat:@"Legacy iOS Kit %@\nLaunches: %ld\nKeychain: %@\nTesting HTTP guard…", LIKVersion, (long)count, keychainOK ? @"OK" : @"FAILED"], [UIFont systemFontOfSize:24], p);
    label.textAlignment = NSTextAlignmentCenter; label.translatesAutoresizingMaskIntoConstraints = NO;
    [self.view addSubview:label];
    [NSLayoutConstraint activateConstraints:@[
      [label.centerXAnchor constraintEqualToAnchor:self.view.centerXAnchor],
      [label.centerYAnchor constraintEqualToAnchor:self.view.centerYAnchor],
      [label.widthAnchor constraintLessThanOrEqualToAnchor:self.view.widthAnchor multiplier:0.9]]];
    LIKHTTPClient *client = [LIKHTTPClient new];
    [client sendRequest:[NSURLRequest requestWithURL:[NSURL URLWithString:@"http://example.invalid/"]] completion:^(id json, NSInteger httpStatus, NSError *error) {
       BOOL ok = [error.domain isEqualToString:LIKErrorDomain] && error.code == LIKErrorInsecureTransport && httpStatus == 0;
       label.text = [label.text stringByAppendingFormat:@"\nHTTP guard: %@", ok ? @"OK" : @"FAILED"];
    }];
}
@end
@interface DemoDelegate : UIResponder <UIApplicationDelegate>
@property (nonatomic, strong) UIWindow *window;
@end
@implementation DemoDelegate
- (BOOL)application:(UIApplication *)application didFinishLaunchingWithOptions:(NSDictionary *)options {
    self.window = [[UIWindow alloc] initWithFrame:[UIScreen mainScreen].bounds];
    self.window.rootViewController = [DemoController new]; [self.window makeKeyAndVisible]; return YES;
}
@end
int main(int argc, char **argv) { @autoreleasepool { return UIApplicationMain(argc, argv, nil, NSStringFromClass([DemoDelegate class])); } }
