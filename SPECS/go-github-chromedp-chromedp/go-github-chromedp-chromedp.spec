# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           chromedp
%define go_import_path  github.com/chromedp/chromedp

Name:           go-github-chromedp-chromedp
Version:        0.16.0
Release:        %autorelease
Summary:        Chrome DevTools browser automation for Go
License:        MIT
URL:            https://github.com/chromedp/chromedp
#!RemoteAsset:  sha256:bd7689a02d9c99d46ef063b2259e4b6f4cef2fc505c2e5eaa91af04277a0db2f
Source0:        https://github.com/chromedp/chromedp/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# These browser integration tests require Chrome, unavailable in the OBS
# repositories on both target architectures. All packages still compile and
# browser-independent tests run with failures remaining fatal.
BuildOption(check):  -skip '^(TestAtLeast|TestAttachingToWorkers|TestAttributeValue|TestAttributes|TestAttributesAll|TestBrowserContext|TestByJSPath|TestCancelError|TestCaptureScreenshot|TestClear|TestClick|TestCloseDialog|TestCombinedOutput|TestCombinedOutputError|TestComputedStyle|TestDimensions|TestDirectCloseBrowser|TestDirectCloseTarget|TestDoubleClick|TestDownloadIntoDir|TestEmulate|TestEnv|TestEvaluateBytes|TestEvaluateNil|TestEvaluateNumber|TestEvaluateRemoteObject|TestEvaluateString|TestExecAllocator|TestExecAllocatorCancelParent|TestExecAllocatorCombinedOutputPanic|TestExecAllocatorKillBrowser|TestExecAllocatorMissingWebsocketAddr|TestFileUpload|TestFocusBlur|TestFromNode|TestFullScreenshot|TestGracefulBrowserShutdown|TestInnerHTML|TestKeyEvent|TestKeyEventNode|TestLargeEventCount|TestLargeOutboundMessages|TestLargeQuery|TestListenBrowser|TestListenCancel|TestListenTarget|TestLocation|TestLogOptions|TestMatchedStyle|TestModifyCmdFunc|TestMouseClickNode|TestMouseClickOffscreenNode|TestMouseClickXY|TestNavigate|TestNavigateBack|TestNavigateCancelled|TestNavigateContextTimeout|TestNavigateForward|TestNavigateToHistoryEntry|TestNavigateWhileLoading|TestNavigateWithoutWaitingForLoad|TestNavigationEntries|TestNoRetryForInvalidSelector|TestNodeIDs|TestNodeOp|TestNodes|TestOuterHTML|TestPDFBackground|TestPDFTemplate|TestPoll|TestPollFrame|TestPollRemoteObject|TestPollTimeout|TestPrematureCancel|TestPrematureCancelTab|TestQueryIframe|TestReload|TestRemoteAllocator|TestRemoveAttribute|TestReset|TestRetryInterval|TestRunResponse|TestRunResponse_noResponse|TestSVGFullXPath|TestScreenshot|TestScreenshotHighDPI|TestScreenshotScale|TestScrollIntoView|TestSendKeys|TestSetAttributeValue|TestSetAttributes|TestSetValue|TestStartsWithNonBlankTab|TestStop|TestSubmit|TestTargets|TestText|TestTextContent|TestTitle|TestValue|TestValueUndefined|TestWaitEnabled|TestWaitNewTarget|TestWaitNotPresent|TestWaitNotVisible|TestWaitReady|TestWaitReadyReuseAction|TestWaitSelected|TestWaitVisible|TestWebGL|TestWithBrowserOptionAlreadyAllocated)$|^ExampleTitle$|^ExampleRunResponse$|^ExampleExecAllocator$|^ExampleNewContext_reuseBrowser$|^ExampleNewContext_manyTabs$|^ExampleListenTarget_consoleLog$|^ExampleWaitNewTarget$|^ExampleListenTarget_acceptAlert$|^Example_retrieveHTML$|^ExampleEmulate$|^ExamplePrintToPDF$|^ExampleByJSPath$|^ExampleFromNode$|^Example_dump$|^Example_documentDump$|^ExampleFullScreenshot$|^ExampleEvaluate$'

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/chromedp/cdproto)
BuildRequires:  go(github.com/go-json-experiment/json)
BuildRequires:  go(github.com/gobwas/ws)
BuildRequires:  go(github.com/ledongthuc/pdf)
BuildRequires:  go(github.com/orisano/pixelmatch)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/chromedp/cdproto)
Requires:       go(github.com/go-json-experiment/json)
Requires:       go(github.com/gobwas/ws)

%description
Chromedp controls Chrome-compatible browsers through the DevTools
Protocol using a Go task and context API.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
