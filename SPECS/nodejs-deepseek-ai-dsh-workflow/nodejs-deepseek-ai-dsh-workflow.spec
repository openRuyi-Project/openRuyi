# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-workflow
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Workflow capability seam: ctx.workflowEngine service, run vocabulary, and workflow/* events
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:a15b7c180e323c4ab9e14cccdc5a22d863ef6bd1aa7212e52df0f38e6526a12e
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-workflow/-/dsh-workflow-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-workflow) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/dsh-agent) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-llm) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-session) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-agent) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-llm) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-session) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Workflow capability seam: ctx.workflowEngine service, run vocabulary, and workflow/* events

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-workflow/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-workflow/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-workflow

%changelog
%autochangelog
