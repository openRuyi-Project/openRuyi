# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-client-ui-primitives
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Pure React atoms for the dsh web UI: controls, icons, markdown, and JSON inspectors (zero cordis)
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:71555416110e397460985de6f7ee441902967f6058ea7e922e54beeac237c904
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-client-ui-primitives/-/dsh-client-ui-primitives-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-client-ui-primitives) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Pure React atoms for the dsh web UI: controls, icons, markdown, and JSON inspectors (zero cordis)

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-primitives/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-primitives/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-primitives

%changelog
%autochangelog
